import os
import streamlit as st
import mysql.connector
from urllib.parse import quote_plus
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase
from dotenv import load_dotenv
import pandas as pd
import re
import plotly.express as px

# Load environment variables
load_dotenv()

# ---- Database Config ----
db_config = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "your_password",
    "database": "your_database_name"
}

# ---- Connect MySQL (URL-encode password) ----
@st.cache_resource
def get_database():
    encoded_password = quote_plus(db_config["password"])
    return SQLDatabase.from_uri(
        f"mysql+mysqlconnector://{db_config['user']}:{encoded_password}@"
        f"{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )

@st.cache_resource
def get_llm():
    return GoogleGenerativeAI(
        model="gemini-2.0-flash", 
        google_api_key="your_gemini_api_key"
    )

@st.cache_resource
def get_chain():
    db = get_database()
    llm = get_llm()
    return create_sql_query_chain(llm, db)

def extract_sql_from_response(response):
    """Extract clean SQL from LLM response that might contain markdown formatting"""
    if not response:
        return None
    
    # Remove markdown code blocks
    if "```" in response:
        pattern = r'```(?:mysql|sql)?\s*(.*?)\s*```'
        match = re.search(pattern, response, re.DOTALL | re.IGNORECASE)
        if match:
            return match.group(1).strip()
    
    # If no code blocks, look for SELECT statement
    if "SELECT" in response.upper():
        start_idx = response.upper().find("SELECT")
        return response[start_idx:].strip()
    
    return response.strip()

def execute_query(question):
    """Execute query and return formatted results"""
    try:
        chain = get_chain()
        db = get_database()
        
        response = chain.invoke({"question": question})
        sql_query = extract_sql_from_response(response)
        
        if not sql_query:
            return None, None, "Could not extract SQL query"
        
        # Remove LIMIT clause to get all results
        sql_query_clean = re.sub(r'\s+LIMIT\s+\d+', '', sql_query, flags=re.IGNORECASE)
        
        # Execute SQL
        result = db.run(sql_query_clean)
        
        # Convert to DataFrame
        if result and isinstance(result, str):
            # Check if result is in tuple format like "[('name1',), ('name2',)]"
            if result.startswith('[') and result.endswith(']'):
                try:
                    # Parse tuple format
                    import ast
                    parsed_result = ast.literal_eval(result)
                    if isinstance(parsed_result, list) and len(parsed_result) > 0:
                        # Flatten tuples and create DataFrame
                        flattened_data = []
                        for item in parsed_result:
                            if isinstance(item, tuple):
                                flattened_data.append(list(item))
                            else:
                                flattened_data.append([item])
                        
                        if flattened_data:
                            # Create DataFrame with proper column names
                            max_cols = max(len(row) for row in flattened_data)
                            columns = [f'Column_{i+1}' for i in range(max_cols)]
                            result_df = pd.DataFrame(flattened_data, columns=columns)
                        else:
                            result_df = pd.DataFrame([result], columns=['Result'])
                    else:
                        result_df = pd.DataFrame([result], columns=['Result'])
                except:
                    # Fallback to original parsing
                    lines = result.strip().split('\n')
                    if len(lines) > 1:
                        headers = lines[0].split('\t')
                        data = [line.split('\t') for line in lines[1:] if line.strip()]
                        result_df = pd.DataFrame(data, columns=headers)
                    else:
                        result_df = pd.DataFrame([result], columns=['Result'])
            else:
                # Parse tab-separated result
                lines = result.strip().split('\n')
                if len(lines) > 1:
                    headers = lines[0].split('\t')
                    data = [line.split('\t') for line in lines[1:] if line.strip()]
                    result_df = pd.DataFrame(data, columns=headers)
                else:
                    result_df = pd.DataFrame([result], columns=['Result'])
        else:
            result_df = pd.DataFrame([result], columns=['Result'])
        
        return sql_query_clean, result_df, None
        
    except Exception as e:
        return None, None, str(e)

def should_show_pie_chart(result_df, sql_query):
    """Determine if we should show a pie chart"""
    if result_df is None or len(result_df) == 0:
        return False
    
    sql_lower = sql_query.lower() if sql_query else ""
    
    # Check for count/aggregation queries
    has_count = 'count' in sql_lower
    has_group_by = 'group by' in sql_lower
    
    # Check if we have 2 columns (category and count)
    has_two_columns = len(result_df.columns) == 2
    
    # Check if second column is numeric (count) - try to convert to numeric
    has_numeric_count = False
    if len(result_df.columns) >= 2:
        try:
            # Try to convert second column to numeric
            pd.to_numeric(result_df.iloc[:, 1], errors='coerce')
            has_numeric_count = True
        except:
            has_numeric_count = False
    
    # Check if we have reasonable number of categories (2-15)
    reasonable_categories = 2 <= len(result_df) <= 15
    
    # Debug information
    print(f"Debug - has_count: {has_count}, has_group_by: {has_group_by}")
    print(f"Debug - has_two_columns: {has_two_columns}, has_numeric_count: {has_numeric_count}")
    print(f"Debug - reasonable_categories: {reasonable_categories}, df_shape: {result_df.shape}")
    print(f"Debug - columns: {list(result_df.columns)}")
    
    return has_count and has_group_by and has_two_columns and has_numeric_count and reasonable_categories

def create_pie_chart(result_df):
    """Create pie chart from DataFrame"""
    if len(result_df.columns) >= 2:
        category_col = result_df.columns[0]
        count_col = result_df.columns[1]
        
        fig = px.pie(result_df, 
                    names=category_col, 
                    values=count_col,
                    title=f"Distribution by {category_col}")
        return fig
    return None

# ---- Streamlit UI ----
st.set_page_config(
    page_title=" SQL Assistant",
    page_icon="💬😀",
    layout="centered"
)

# Simple header
st.markdown("## 💬 😀 SQL Assistant")
st.markdown("Ask questions about student data and get instant answers!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            # Display SQL query
            if "sql_query" in message:
                st.code(message["sql_query"], language="sql")
            
            # Display results
            if "result_df" in message:
                result_df = message["result_df"]
                
                # Check if we should show pie chart
                if should_show_pie_chart(result_df, message.get("sql_query", "")):
                    # Show table and pie chart side by side
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**📊 Data Table:**")
                        st.dataframe(result_df, use_container_width=True)
                    
                    with col2:
                        st.markdown("**🥧 Pie Chart:**")
                        fig = create_pie_chart(result_df)
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                else:
                    # Show only table
                    st.markdown("**📊 Results:**")
                    st.dataframe(result_df, use_container_width=True)
        else:
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask your question..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Getting your answer..."):
            sql_query, result_df, error = execute_query(prompt)
            
            if error:
                st.error(f"❌ Error: {error}")
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": f"Error: {error}"
                })
            elif sql_query is not None and result_df is not None:
                # Display SQL query
                st.code(sql_query, language="sql")
                
                # Display results
                show_pie = should_show_pie_chart(result_df, sql_query)
                st.write(f"Debug: Should show pie chart? {show_pie}")
                
                if show_pie:
                    # Show table and pie chart side by side
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**📊 Data Table:**")
                        st.dataframe(result_df, use_container_width=True)
                    
                    with col2:
                        st.markdown("**🥧 Pie Chart:**")
                        fig = create_pie_chart(result_df)
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.write("Could not create pie chart")
                else:
                    # Show only table
                    st.markdown("**📊 Results:**")
                    st.dataframe(result_df, use_container_width=True)
                
                # Add assistant response to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "sql_query": sql_query,
                    "result_df": result_df
                })
            else:
                st.error("❌ Could not process your question")
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": "Could not process your question"
                })

# Footer
st.markdown("---")

