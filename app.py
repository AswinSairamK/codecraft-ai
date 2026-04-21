# ============================================================
# CodeCraft AI — Your AI Coding Partner
# ============================================================
# Write, debug, review, explain, convert, optimize code
# Powered by Groq (Llama 3.3 70B)
# ============================================================

import streamlit as st
import os
from datetime import datetime

# --- Page Config ---
st.set_page_config(
    page_title="CodeCraft AI",
    page_icon="</>>",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #6C3CE1 0%, #9B6DFF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-top: -10px;
        margin-bottom: 30px;
    }
    .code-output {
        background: #1E1E1E;
        border-radius: 12px;
        padding: 5px;
        margin: 10px 0;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 4px; }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 8px 16px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# AI Service — Groq Integration
# ============================================================

SUPPORTED_LANGUAGES = [
    "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "C",
    "Go", "Rust", "Ruby", "PHP", "Swift", "Kotlin", "Scala",
    "SQL", "HTML/CSS", "React JSX", "Vue", "Shell/Bash",
    "R", "MATLAB", "Dart", "Perl", "Lua", "Haskell"
]

def call_ai(system_prompt: str, user_prompt: str, max_tokens: int = 2000) -> str:
    """Call Groq AI API."""
    try:
        api_key = os.getenv("GROQ_API_KEY", "")
        if not api_key:
            try:
                api_key = st.secrets.get("GROQ_API_KEY", "")
            except:
                pass
        if not api_key:
            return "ERROR: Add GROQ_API_KEY to use AI features. Set it in .streamlit/secrets.toml or as environment variable."

        import requests
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "max_tokens": max_tokens,
                "temperature": 0.2
            },
            timeout=60
        )
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def extract_code_block(text):
    """Extract code from markdown code blocks if present."""
    if "```" in text:
        parts = text.split("```")
        if len(parts) >= 3:
            code_block = parts[1]
            # Remove language identifier from first line
            lines = code_block.split("\n")
            if lines[0].strip().lower() in [l.lower() for l in SUPPORTED_LANGUAGES] + ["python", "javascript", "js", "ts", "java", "cpp", "c", "go", "rust", "ruby", "php", "sql", "html", "css", "bash", "sh", "jsx", "tsx", "kotlin", "scala", "r", "dart", "perl", "lua", "haskell", "csharp", "typescript"]:
                return "\n".join(lines[1:]).strip()
            return code_block.strip()
    return text

# ============================================================
# Session State
# ============================================================
if "history" not in st.session_state:
    st.session_state.history = []

# ============================================================
# Sidebar
# ============================================================
with st.sidebar:
    st.markdown("## </>  CodeCraft AI")
    st.markdown("---")
    st.markdown("### Your AI Coding Partner")
    st.markdown("Write, debug, review, and learn code powered by AI.")
    st.markdown("---")

    st.markdown("### Supported Languages")
    cols = st.columns(2)
    for i, lang in enumerate(SUPPORTED_LANGUAGES[:16]):
        with cols[i % 2]:
            st.markdown(f"- {lang}")

    st.markdown("---")
    st.markdown("### Session History")
    st.markdown(f"**Requests:** {len(st.session_state.history)}")

    if st.button("Clear History", use_container_width=True):
        st.session_state.history = []
        st.rerun()

# ============================================================
# Main Content
# ============================================================

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13, tab14, tab15, tab16 = st.tabs([
    "Generate",
    "Debug",
    "Review",
    "Explain",
    "Convert",
    "Optimize",
    "Document",
    "Test Gen",
    "API Gen",
    "SQL Builder",
    "Regex",
    "Git Helper",
    "Algorithms",
    "Patterns",
    "Code Diff",
    "Playground"
])

# ==========================================================
# TAB 1: Code Generator
# ==========================================================
with tab1:
    st.markdown("### Generate Code")
    st.markdown("Describe what you want in plain English. Get working code in any language.")

    col1, col2 = st.columns([3, 1])
    with col1:
        gen_prompt = st.text_area(
            "What do you want to build?",
            placeholder="Examples:\n- A function to find duplicates in a list\n- REST API with FastAPI for a todo app\n- Binary search implementation\n- Web scraper using BeautifulSoup\n- Database connection class with retry logic",
            height=150,
            key="gen_prompt"
        )
    with col2:
        gen_lang = st.selectbox("Language:", SUPPORTED_LANGUAGES, key="gen_lang")
        gen_level = st.selectbox("Complexity:", ["Beginner (simple, with comments)", "Intermediate (clean, efficient)", "Advanced (optimized, production-ready)"], key="gen_level")
        gen_include = st.multiselect("Include:", ["Error handling", "Type hints", "Logging", "Comments", "Examples"], default=["Error handling", "Comments"], key="gen_include")

    if gen_prompt and st.button("Generate Code", type="primary", key="gen_btn"):
        with st.spinner("Generating code..."):
            includes = ", ".join(gen_include) if gen_include else "none specified"
            system = f"""You are an expert {gen_lang} developer. Generate clean, working code based on the user's description.
Rules:
1. Write ONLY the code. No explanations before or after.
2. Use {gen_level.split('(')[0].strip()} level code.
3. Include: {includes}
4. Use proper {gen_lang} conventions and idioms.
5. Make the code complete and runnable.
6. Wrap the code in a markdown code block with the language identifier."""

            result = call_ai(system, gen_prompt)

            st.markdown("#### Generated Code")
            st.code(extract_code_block(result), language=gen_lang.lower().replace("/", "").replace(" ", "").replace("jsx", "javascript").replace("shell/bash", "bash").replace("html/css", "html").replace("c++", "cpp").replace("c#", "csharp"))

            # Show full response if there's explanation
            if result.count("```") >= 2:
                with st.expander("Full AI Response"):
                    st.markdown(result)

            st.session_state.history.append({"type": "Generate", "lang": gen_lang, "prompt": gen_prompt[:100]})

# ==========================================================
# TAB 2: Code Debugger
# ==========================================================
with tab2:
    st.markdown("### Debug Code")
    st.markdown("Paste your code and error message. Get the fix with explanation.")

    col1, col2 = st.columns(2)
    with col1:
        debug_code = st.text_area(
            "Your code:",
            placeholder="Paste your buggy code here...",
            height=250,
            key="debug_code"
        )
    with col2:
        debug_error = st.text_area(
            "Error message:",
            placeholder="Paste the error/traceback here...",
            height=150,
            key="debug_error"
        )
        debug_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="debug_lang")
        debug_context = st.text_input("Additional context (optional):", placeholder="e.g., using Python 3.12, Django 5.0", key="debug_context")

    if debug_code and st.button("Fix My Code", type="primary", key="debug_btn"):
        with st.spinner("Analyzing and fixing..."):
            lang_hint = f"The code is written in {debug_lang}." if debug_lang != "Auto-detect" else "Auto-detect the programming language."
            context = f"\nAdditional context: {debug_context}" if debug_context else ""

            system = f"""You are an expert debugger. Analyze the code and error, then provide a fix.
{lang_hint}

Your response MUST follow this exact format:

## Bug Found
Explain what's wrong in 1-2 sentences.

## Why It Happens
Explain the root cause in 2-3 sentences.

## Fixed Code
## What Changed
List the specific changes made (1-3 bullet points).

## Prevention Tip
One tip to avoid this bug in the future."""

            user_msg = f"Code:\n```\n{debug_code}\n```\n\nError:\n```\n{debug_error}\n```{context}"
            result = call_ai(system, user_msg, max_tokens=3000)

            st.markdown("#### Diagnosis & Fix")
            st.markdown(result)

            st.session_state.history.append({"type": "Debug", "lang": debug_lang, "prompt": debug_error[:100]})

# ==========================================================
# TAB 3: Code Review
# ==========================================================
with tab3:
    st.markdown("### Code Review")
    st.markdown("Get a professional code review with scoring, best practices, and refactored version.")

    review_code = st.text_area(
        "Paste code to review:",
        placeholder="Paste your code here for a professional review...",
        height=300,
        key="review_code"
    )

    col1, col2 = st.columns(2)
    with col1:
        review_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="review_lang")
    with col2:
        review_focus = st.multiselect(
            "Focus areas:",
            ["Best Practices", "Security", "Performance", "Readability", "Error Handling", "Testing", "Architecture"],
            default=["Best Practices", "Performance", "Readability"],
            key="review_focus"
        )

    if review_code and st.button("Review My Code", type="primary", key="review_btn"):
        with st.spinner("Reviewing code..."):
            focus = ", ".join(review_focus)
            lang_hint = f"The code is in {review_lang}." if review_lang != "Auto-detect" else "Auto-detect the language."

            system = f"""You are a senior software engineer conducting a code review.
{lang_hint}
Focus on: {focus}

Your response MUST follow this exact format:

## Overall Score: X/10

## Strengths
- List 2-3 things done well

## Issues Found
For each issue:
- **[Severity: Critical/Major/Minor]** Description of the issue and why it matters

## Security Concerns
- List any security issues (or "None found")

## Performance Notes
- Any performance observations

## Refactored Code
## Summary
2-3 sentence summary with key recommendation."""

            result = call_ai(system, f"Review this code:\n```\n{review_code}\n```", max_tokens=3000)

            st.markdown("#### Code Review Report")
            st.markdown(result)

            st.session_state.history.append({"type": "Review", "lang": review_lang, "prompt": "Code review"})

# ==========================================================
# TAB 4: Code Explainer
# ==========================================================
with tab4:
    st.markdown("### Code Explainer")
    st.markdown("Paste any code and get a clear, detailed explanation.")

    explain_code = st.text_area(
        "Paste code to explain:",
        placeholder="Paste code you want to understand...",
        height=300,
        key="explain_code"
    )

    col1, col2 = st.columns(2)
    with col1:
        explain_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="explain_lang")
    with col2:
        explain_level = st.selectbox(
            "Explanation level:",
            ["Beginner (explain like I'm new to coding)", "Intermediate (I know basics, explain the logic)", "Expert (focus on patterns, complexity, design decisions)"],
            key="explain_level"
        )

    if explain_code and st.button("Explain This Code", type="primary", key="explain_btn"):
        with st.spinner("Analyzing code..."):
            level = explain_level.split("(")[0].strip()
            lang_hint = f"The code is in {explain_lang}." if explain_lang != "Auto-detect" else "Auto-detect the language."

            system = f"""You are a patient, expert coding teacher. Explain code at {level} level.
{lang_hint}

Your response MUST include:

## Overview
What does this code do? (2-3 sentences)

## Line-by-Line Breakdown
Go through the code section by section. For each section:
- Quote the relevant lines
- Explain what they do and WHY

## Key Concepts Used
List the programming concepts/patterns used (e.g., recursion, list comprehension, closures)

## How It Works (Step by Step)
Walk through what happens when this code runs, with an example

## Potential Improvements
1-2 suggestions for making the code better

Adjust detail level for {level} audience."""

            result = call_ai(system, f"Explain this code:\n```\n{explain_code}\n```", max_tokens=3000)

            st.markdown("#### Code Explanation")
            st.markdown(result)

            st.session_state.history.append({"type": "Explain", "lang": explain_lang, "prompt": "Code explanation"})

# ==========================================================
# TAB 5: Language Converter
# ==========================================================
with tab5:
    st.markdown("### Language Converter")
    st.markdown("Convert code from one language to another while preserving logic.")

    convert_code = st.text_area(
        "Paste source code:",
        placeholder="Paste the code you want to convert...",
        height=250,
        key="convert_code"
    )

    col1, col2, col3 = st.columns([2, 1, 2])
    with col1:
        from_lang = st.selectbox("From:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="from_lang")
    with col2:
        st.markdown("<div style='text-align:center; padding-top:30px; font-size:24px;'>--></div>", unsafe_allow_html=True)
    with col3:
        to_lang = st.selectbox("To:", SUPPORTED_LANGUAGES, index=1, key="to_lang")

    convert_options = st.multiselect(
        "Conversion options:",
        ["Use target language idioms", "Add comments explaining differences", "Preserve variable names", "Add error handling"],
        default=["Use target language idioms", "Add comments explaining differences"],
        key="convert_opts"
    )

    if convert_code and st.button("Convert Code", type="primary", key="convert_btn"):
        with st.spinner(f"Converting to {to_lang}..."):
            opts = ", ".join(convert_options)
            from_hint = f"from {from_lang}" if from_lang != "Auto-detect" else "(auto-detect source language)"

            system = f"""You are an expert polyglot programmer. Convert code {from_hint} to {to_lang}.

Rules:
1. {opts}
2. Maintain the same functionality exactly
3. Use proper {to_lang} conventions, patterns, and standard library
4. If certain features don't exist in {to_lang}, provide the closest equivalent
5. The converted code must be complete and runnable

Your response format:

## Converted Code
```{to_lang.lower()}
[Converted code here]
```

## Conversion Notes
- List key differences between the two implementations
- Any caveats or limitations of the conversion"""

            result = call_ai(system, f"Convert this code to {to_lang}:\n```\n{convert_code}\n```", max_tokens=3000)

            st.markdown(f"#### Converted to {to_lang}")
            st.markdown(result)

            st.session_state.history.append({"type": "Convert", "lang": f"{from_lang} -> {to_lang}", "prompt": "Language conversion"})

# ==========================================================
# TAB 6: Code Optimizer
# ==========================================================
with tab6:
    st.markdown("### Code Optimizer")
    st.markdown("Get an optimized version of your code with performance analysis.")

    optimize_code = st.text_area(
        "Paste code to optimize:",
        placeholder="Paste code that needs optimization...",
        height=300,
        key="optimize_code"
    )

    col1, col2 = st.columns(2)
    with col1:
        opt_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="opt_lang")
    with col2:
        opt_focus = st.multiselect(
            "Optimize for:",
            ["Time Complexity", "Space Complexity", "Readability", "Memory Usage", "CPU Usage", "Code Size"],
            default=["Time Complexity", "Readability"],
            key="opt_focus"
        )

    if optimize_code and st.button("Optimize Code", type="primary", key="opt_btn"):
        with st.spinner("Analyzing and optimizing..."):
            focus = ", ".join(opt_focus)
            lang_hint = f"The code is in {opt_lang}." if opt_lang != "Auto-detect" else "Auto-detect the language."

            system = f"""You are a performance optimization expert. Analyze and optimize the code.
{lang_hint}
Optimize for: {focus}

Your response MUST follow this format:

## Performance Analysis (Before)
- Time Complexity: O(?)
- Space Complexity: O(?)
- Issues identified: list them

## Optimized Code

## Performance Analysis (After)
- Time Complexity: O(?)
- Space Complexity: O(?)

## What Changed
For each optimization:
- **Change:** What was modified
- **Impact:** How it improves performance
- **Trade-off:** Any downsides (if applicable)

## Benchmark Comparison
Show a simple comparison table of before vs after metrics."""

            result = call_ai(system, f"Optimize this code:\n```\n{optimize_code}\n```", max_tokens=3000)

            st.markdown("#### Optimization Report")
            st.markdown(result)

            st.session_state.history.append({"type": "Optimize", "lang": opt_lang, "prompt": "Code optimization"})

# ==========================================================
# TAB 7: Documentation Generator
# ==========================================================
with tab7:
    st.markdown("### Documentation Generator")
    st.markdown("Auto-generate professional documentation for your code.")

    doc_code = st.text_area(
        "Paste code to document:",
        placeholder="Paste your code here...",
        height=300,
        key="doc_code"
    )

    col1, col2 = st.columns(2)
    with col1:
        doc_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="doc_lang")
    with col2:
        doc_style = st.selectbox(
            "Documentation style:",
            ["Google Style (Python)", "NumPy Style (Python)", "JSDoc (JavaScript)", "Javadoc (Java)", "XML Comments (C#)", "GoDoc (Go)", "RustDoc (Rust)", "General (any language)"],
            key="doc_style"
        )

    doc_type = st.multiselect(
        "Generate:",
        ["Inline docstrings/comments", "README section", "API documentation", "Usage examples", "Changelog entry"],
        default=["Inline docstrings/comments", "Usage examples"],
        key="doc_type"
    )

    if doc_code and st.button("Generate Documentation", type="primary", key="doc_btn"):
        with st.spinner("Generating documentation..."):
            doc_types = ", ".join(doc_type)
            lang_hint = f"The code is in {doc_lang}." if doc_lang != "Auto-detect" else "Auto-detect the language."

            system = f"""You are a technical documentation expert. Generate professional documentation.
{lang_hint}
Style: {doc_style}
Generate: {doc_types}

Your response should include all requested documentation types.
For inline docstrings: show the complete code WITH docstrings/comments added.
For README: write a proper README section with description, usage, parameters, and examples.
For API docs: create endpoint-style documentation if applicable.
For usage examples: show 2-3 practical usage examples.
For changelog: write a changelog entry in Keep a Changelog format.

Make the documentation clear, complete, and professional."""

            result = call_ai(system, f"Document this code:\n```\n{doc_code}\n```", max_tokens=3000)

            st.markdown("#### Generated Documentation")
            st.markdown(result)

            st.session_state.history.append({"type": "Document", "lang": doc_lang, "prompt": "Documentation"})

# ==========================================================
# TAB 8: Unit Test Generator
# ==========================================================
with tab8:
    st.markdown("### Unit Test Generator")
    st.markdown("Auto-generate comprehensive unit tests for your code.")

    test_code = st.text_area(
        "Paste code to test:",
        placeholder="Paste functions/classes you want to generate tests for...",
        height=300,
        key="test_code"
    )

    col1, col2 = st.columns(2)
    with col1:
        test_lang = st.selectbox("Language:", ["Auto-detect"] + SUPPORTED_LANGUAGES, key="test_lang")
    with col2:
        test_framework = st.selectbox(
            "Testing framework:",
            ["Auto-detect", "pytest (Python)", "unittest (Python)", "Jest (JavaScript)", "Mocha (JavaScript)", "JUnit (Java)", "NUnit (C#)", "Go test", "RSpec (Ruby)", "PHPUnit (PHP)"],
            key="test_framework"
        )

    test_types = st.multiselect(
        "Test types:",
        ["Happy path (normal cases)", "Edge cases", "Boundary values", "Error handling", "Type checking", "Performance tests", "Integration tests"],
        default=["Happy path (normal cases)", "Edge cases", "Error handling"],
        key="test_types"
    )

    if test_code and st.button("Generate Tests", type="primary", key="test_btn"):
        with st.spinner("Generating unit tests..."):
            types = ", ".join(test_types)
            lang_hint = f"The code is in {test_lang}." if test_lang != "Auto-detect" else "Auto-detect the language."
            framework_hint = f"Use {test_framework} framework." if test_framework != "Auto-detect" else "Use the most common testing framework for the detected language."

            system = f"""You are a QA engineer and testing expert. Generate comprehensive unit tests.
{lang_hint}
{framework_hint}
Include these test types: {types}

Your response MUST include:

## Test Strategy
Brief description of what's being tested and the approach (2-3 sentences)

## Unit Tests

## Test Cases Summary
| Test Name | Type | What It Tests |
|-----------|------|---------------|
| ... | ... | ... |

## Coverage Notes
- What's covered
- What might need additional testing
- Suggested edge cases to add

Make tests thorough, well-named, and include assertions with meaningful messages."""

            result = call_ai(system, f"Generate unit tests for this code:\n```\n{test_code}\n```", max_tokens=3000)

            st.markdown("#### Generated Tests")
            st.markdown(result)

            st.session_state.history.append({"type": "Test Gen", "lang": test_lang, "prompt": "Unit tests"})

# ==========================================================
# TAB 9: API Endpoint Generator
# ==========================================================
with tab9:
    st.markdown("### API Endpoint Generator")
    st.markdown("Describe your API endpoints in plain English. Get complete backend code.")

    api_desc = st.text_area(
        "Describe your API:",
        placeholder="Examples:\n- A user authentication API with register, login, logout, and profile endpoints\n- CRUD API for a blog with posts, comments, and tags\n- E-commerce API with products, cart, and orders\n- File upload API with validation and storage",
        height=150,
        key="api_desc"
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        api_framework = st.selectbox(
            "Framework:",
            ["FastAPI (Python)", "Flask (Python)", "Express.js (Node)", "Django REST (Python)",
             "Spring Boot (Java)", "Gin (Go)", "Rails (Ruby)", "ASP.NET (C#)"],
            key="api_framework"
        )
    with col2:
        api_db = st.selectbox(
            "Database:",
            ["None (in-memory)", "PostgreSQL", "MySQL", "MongoDB", "SQLite", "Redis"],
            key="api_db"
        )
    with col3:
        api_features = st.multiselect(
            "Include:",
            ["Authentication (JWT)", "Input validation", "Error handling", "CORS", "Pagination",
             "Rate limiting", "Swagger/OpenAPI docs", "Database models"],
            default=["Input validation", "Error handling", "Swagger/OpenAPI docs"],
            key="api_features"
        )

    if api_desc and st.button("Generate API", type="primary", key="api_btn"):
        with st.spinner("Generating API code..."):
            features = ", ".join(api_features) if api_features else "basic setup"

            system = f"""You are a backend API expert. Generate a complete, production-ready API.
Framework: {api_framework}
Database: {api_db}
Features: {features}

Your response MUST include:

## Project Structure
Show the file/folder structure

## Dependencies
List required packages/dependencies to install (pip install or npm install command)

## Main Application Code

## Models / Schemas

## Example Requests
Show curl or httpie examples for each endpoint:
- Method, URL, headers, body, expected response

## Setup Instructions
Step-by-step to run the API locally (3-5 steps)

Make the code complete, well-structured, and production-ready."""

            result = call_ai(system, f"Generate this API:\n{api_desc}", max_tokens=4000)

            st.markdown("#### Generated API")
            st.markdown(result)

            st.session_state.history.append({"type": "API Gen", "lang": api_framework, "prompt": api_desc[:100]})

# ==========================================================
# TAB 10: SQL Query Builder
# ==========================================================
with tab10:
    st.markdown("### SQL Query Builder")
    st.markdown("Describe your database and query in plain English. Get optimized SQL.")

    sql_tabs = st.tabs(["Query Builder", "Schema Designer", "Query Optimizer"])

    with sql_tabs[0]:
        st.markdown("#### Build SQL from English")

        sql_schema = st.text_area(
            "Describe your tables (or paste schema):",
            placeholder="Examples:\n- I have a users table with id, name, email, created_at and an orders table with id, user_id, product, amount, status, order_date\n- OR paste: CREATE TABLE users (id INT, name VARCHAR...)",
            height=100,
            key="sql_schema"
        )

        sql_query_desc = st.text_area(
            "What do you want to query?",
            placeholder="Examples:\n- Get all users who placed more than 3 orders last month\n- Find the top 10 products by revenue\n- Show monthly sales trend with running total\n- Find customers who haven't ordered in 90 days",
            height=100,
            key="sql_query_desc"
        )

        col1, col2 = st.columns(2)
        with col1:
            sql_dialect = st.selectbox("SQL Dialect:", ["PostgreSQL", "MySQL", "SQLite", "SQL Server", "Oracle", "BigQuery", "Snowflake"], key="sql_dialect")
        with col2:
            sql_options = st.multiselect(
                "Include:",
                ["Comments explaining each section", "Performance hints", "Alternative approaches", "Index recommendations"],
                default=["Comments explaining each section"],
                key="sql_options"
            )

        if sql_schema and sql_query_desc and st.button("Generate SQL", type="primary", key="sql_btn"):
            with st.spinner("Generating SQL..."):
                opts = ", ".join(sql_options) if sql_options else "none"

                system = f"""You are a senior database engineer expert in {sql_dialect}.

Your response MUST include:

## SQL Query
```sql
[The complete SQL query with comments]
```

## Explanation
Walk through the query step by step - what each part does and why.

## Performance Notes
- Estimated complexity
- Recommended indexes
- Any potential issues with large datasets

## Alternative Approach
Show one alternative way to write this query (if applicable), explaining trade-offs.

Use proper {sql_dialect} syntax. Include: {opts}"""

                result = call_ai(system, f"Schema:\n{sql_schema}\n\nQuery needed:\n{sql_query_desc}", max_tokens=3000)

                st.markdown("#### Generated SQL")
                st.markdown(result)

                st.session_state.history.append({"type": "SQL Builder", "lang": sql_dialect, "prompt": sql_query_desc[:100]})

    with sql_tabs[1]:
        st.markdown("#### Schema Designer")
        st.markdown("Describe your application. Get a complete database schema.")

        schema_desc = st.text_area(
            "Describe your application:",
            placeholder="Examples:\n- An e-commerce platform with users, products, orders, reviews, and categories\n- A social media app with profiles, posts, comments, likes, and followers\n- A project management tool with teams, projects, tasks, and assignments",
            height=120,
            key="schema_desc"
        )

        col1, col2 = st.columns(2)
        with col1:
            schema_dialect = st.selectbox("Dialect:", ["PostgreSQL", "MySQL", "SQLite", "SQL Server"], key="schema_dialect")
        with col2:
            schema_features = st.multiselect(
                "Include:",
                ["Primary keys", "Foreign keys", "Indexes", "Constraints", "Sample data (INSERT)", "Timestamps"],
                default=["Primary keys", "Foreign keys", "Indexes", "Timestamps"],
                key="schema_features"
            )

        if schema_desc and st.button("Design Schema", type="primary", key="schema_btn"):
            with st.spinner("Designing database schema..."):
                features = ", ".join(schema_features)

                system = f"""You are a database architect. Design a complete, normalized database schema.
Dialect: {schema_dialect}
Include: {features}

Your response MUST include:

## Entity Relationship Summary
List all tables and their relationships in plain English.

## Complete Schema
```sql
[All CREATE TABLE statements with proper types, constraints, keys, indexes]
```

## Sample Data
```sql
[INSERT statements with realistic sample data - at least 3-5 rows per table]
```

## Relationship Diagram (Text)
Show relationships like:
users 1--* orders (one user has many orders)
orders *--1 products (many orders for one product)

Design with proper normalization (3NF), appropriate data types, and indexing strategy."""

                result = call_ai(system, f"Design a schema for:\n{schema_desc}", max_tokens=4000)

                st.markdown("#### Database Schema")
                st.markdown(result)

    with sql_tabs[2]:
        st.markdown("#### SQL Query Optimizer")

        slow_query = st.text_area(
            "Paste your slow SQL query:",
            placeholder="Paste the SQL query you want to optimize...",
            height=200,
            key="slow_query"
        )

        opt_dialect = st.selectbox("Dialect:", ["PostgreSQL", "MySQL", "SQLite", "SQL Server"], key="opt_sql_dialect")

        if slow_query and st.button("Optimize Query", type="primary", key="opt_sql_btn"):
            with st.spinner("Optimizing query..."):
                system = f"""You are a database performance expert specializing in {opt_dialect}.

Analyze and optimize the SQL query.

Your response MUST include:

## Issues Found
List performance problems in the query.

## Optimized Query
```sql
[Optimized version with comments]
```

## What Changed
Explain each optimization and its impact.

## Recommended Indexes
```sql
[CREATE INDEX statements that would help this query]
```

## EXPLAIN Plan Analysis
What the execution plan would likely look like and what to watch for."""

                result = call_ai(system, f"Optimize this {opt_dialect} query:\n```sql\n{slow_query}\n```", max_tokens=3000)

                st.markdown("#### Optimization Report")
                st.markdown(result)

# ==========================================================
# TAB 11: Regex Builder
# ==========================================================
with tab11:
    st.markdown("### Regex Builder")
    st.markdown("Describe your pattern in plain English. Get a tested regex.")

    regex_tabs = st.tabs(["Build Regex", "Explain Regex", "Test Regex"])

    with regex_tabs[0]:
        st.markdown("#### Build from Description")

        regex_desc = st.text_area(
            "Describe the pattern you need:",
            placeholder="Examples:\n- Match email addresses\n- Extract phone numbers in format (xxx) xxx-xxxx or xxx-xxx-xxxx\n- Find all URLs in a text\n- Match dates in DD/MM/YYYY or DD-MM-YYYY format\n- Validate passwords (min 8 chars, 1 upper, 1 lower, 1 digit, 1 special)",
            height=120,
            key="regex_desc"
        )

        col1, col2 = st.columns(2)
        with col1:
            regex_lang = st.selectbox("Language:", ["Python", "JavaScript", "Java", "Go", "PHP", "Ruby", "C#"], key="regex_lang")
        with col2:
            regex_flavor = st.selectbox("Regex flavor:", ["PCRE (most common)", "POSIX", "ECMAScript", "RE2 (Go)"], key="regex_flavor")

        if regex_desc and st.button("Build Regex", type="primary", key="regex_btn"):
            with st.spinner("Building regex..."):
                system = f"""You are a regex expert. Build a regex pattern for {regex_lang} using {regex_flavor} flavor.

Your response MUST include:

## Regex Pattern

## Pattern Breakdown
Explain each part of the regex:
- `part` - what it matches and why

## Code Example
```{regex_lang.lower()}
[Complete working code showing how to use the regex - matching, extracting, validating]
```

## Test Cases
| Input | Should Match? | Result |
|-------|--------------|--------|
| ... | Yes/No | Match/No Match |

Include at least 5 test cases (3 valid matches, 2 non-matches).

## Edge Cases to Consider
List potential edge cases and whether the regex handles them.

## Common Variations
Show 1-2 alternative patterns for slightly different requirements."""

                result = call_ai(system, f"Build a regex for: {regex_desc}", max_tokens=3000)

                st.markdown("#### Generated Regex")
                st.markdown(result)

                st.session_state.history.append({"type": "Regex", "lang": regex_lang, "prompt": regex_desc[:100]})

    with regex_tabs[1]:
        st.markdown("#### Explain a Regex")

        regex_input = st.text_input(
            "Paste a regex pattern:",
            placeholder="e.g., ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$",
            key="regex_input"
        )

        if regex_input and st.button("Explain Regex", type="primary", key="regex_explain_btn"):
            with st.spinner("Analyzing regex..."):
                system = """You are a regex expert. Explain this regex pattern clearly.

Your response MUST include:

## What It Matches
One sentence: what does this regex match?

## Character-by-Character Breakdown
Go through each part:
- `part` - explanation

## Visual Breakdown
Show the regex with annotations:

## Example Matches
Show 3 strings that MATCH and 3 that DON'T MATCH.

## Potential Issues
Any edge cases this regex might miss."""

                result = call_ai(system, f"Explain this regex: {regex_input}")

                st.markdown("#### Regex Explanation")
                st.markdown(result)

    with regex_tabs[2]:
        st.markdown("#### Test a Regex")

        col1, col2 = st.columns(2)
        with col1:
            test_pattern = st.text_input("Regex pattern:", key="test_regex_pattern")
        with col2:
            test_text = st.text_area("Test string(s) (one per line):", height=100, key="test_regex_text")

        if test_pattern and test_text and st.button("Test Regex", type="primary", key="test_regex_btn"):
            import re
            try:
                pattern = re.compile(test_pattern)
                test_lines = test_text.strip().split("\n")

                st.markdown("#### Results")
                for line in test_lines:
                    line = line.strip()
                    if not line:
                        continue
                    match = pattern.search(line)
                    if match:
                        st.success(f"MATCH: `{line}` - Found: `{match.group()}`")
                    else:
                        st.error(f"NO MATCH: `{line}`")

                # Find all matches in combined text
                all_text = "\n".join(test_lines)
                all_matches = pattern.findall(all_text)
                if all_matches:
                    st.markdown(f"**All matches found:** {all_matches}")

            except re.error as e:
                st.error(f"Invalid regex pattern: {str(e)}")

# ==========================================================
# TAB 12: Git Command Helper
# ==========================================================
with tab12:
    st.markdown("### Git Command Helper")
    st.markdown("Describe what you want to do with Git. Get the exact commands.")

    git_tabs = st.tabs(["Command Finder", "Git Workflow", "Fix Git Mistakes"])

    with git_tabs[0]:
        st.markdown("#### Find the Right Command")

        git_desc = st.text_area(
            "What do you want to do?",
            placeholder="Examples:\n- Undo my last commit but keep the changes\n- Merge a branch but squash all commits into one\n- See what changed in a file between two commits\n- Remove a file from git tracking without deleting it\n- Cherry pick a commit from another branch\n- Rebase my branch on top of main",
            height=120,
            key="git_desc"
        )

        if git_desc and st.button("Find Command", type="primary", key="git_btn"):
            with st.spinner("Finding the right command..."):
                system = """You are a Git expert. Help the user find the exact git command they need.

Your response MUST include:

## Command
```bash
[The exact git command(s)]
```

## What It Does
Explain what each part of the command does (2-3 sentences).

## Step by Step
If multiple commands are needed, number them and explain each step.

## Before You Run
Any warnings, prerequisites, or things to check first.

## Related Commands
2-3 related git commands that might also be useful.

## Undo
How to undo this action if something goes wrong.

Be precise. Use the simplest command that achieves the goal."""

                result = call_ai(system, f"I want to: {git_desc}")

                st.markdown("#### Git Command")
                st.markdown(result)

                st.session_state.history.append({"type": "Git", "lang": "Bash", "prompt": git_desc[:100]})

    with git_tabs[1]:
        st.markdown("#### Git Workflow Generator")

        workflow_type = st.selectbox(
            "Select workflow:",
            [
                "Start a new feature (from scratch)",
                "Fix a bug in production",
                "Release a new version",
                "Set up a new project with Git",
                "Collaborate with a team (fork + PR workflow)",
                "Resolve merge conflicts",
                "Set up CI/CD with GitHub Actions",
                "Custom workflow"
            ],
            key="workflow_type"
        )

        custom_workflow = ""
        if workflow_type == "Custom workflow":
            custom_workflow = st.text_input("Describe your workflow:", key="custom_wf")

        if st.button("Generate Workflow", type="primary", key="wf_btn"):
            with st.spinner("Generating workflow..."):
                desc = custom_workflow if workflow_type == "Custom workflow" else workflow_type

                system = """You are a Git workflow expert. Generate a complete, step-by-step Git workflow.

Your response MUST include:

## Workflow: [Name]

### Prerequisites
What should be in place before starting.

### Steps
Number each step with the exact git command and a brief explanation:

1. **Step name**
```bash
git command here
```
Explanation of what this does.

2. **Next step**
...

### Best Practices
3-4 tips for this workflow.

### Common Mistakes
2-3 mistakes to avoid.

Make it practical and copy-paste ready."""

                result = call_ai(system, f"Generate a git workflow for: {desc}")

                st.markdown("#### Git Workflow")
                st.markdown(result)

    with git_tabs[2]:
        st.markdown("#### Fix Git Mistakes")

        mistake_type = st.selectbox(
            "What went wrong?",
            [
                "Committed to the wrong branch",
                "Accidentally deleted a branch",
                "Pushed sensitive data (passwords/keys)",
                "Merge went wrong, need to undo",
                "Lost commits after rebase",
                "Detached HEAD state",
                "Committed too many files (need to split)",
                "Wrong commit message",
                "Need to undo a pushed commit",
                "Other (describe below)"
            ],
            key="mistake_type"
        )

        mistake_detail = ""
        if mistake_type == "Other (describe below)":
            mistake_detail = st.text_input("Describe the problem:", key="mistake_detail")

        if st.button("Fix It", type="primary", key="fix_git_btn"):
            with st.spinner("Finding the fix..."):
                desc = mistake_detail if mistake_type == "Other (describe below)" else mistake_type

                system = """You are a Git recovery expert. Help fix the git mistake.

Your response MUST include:

## The Problem
What happened and why (1-2 sentences).

## The Fix
```bash
[Exact commands to fix it, numbered]
```

## Step-by-Step Explanation
Explain each command and what it does.

## Verify the Fix
```bash
[Commands to verify everything is back to normal]
```

## How to Prevent This
Tips to avoid this mistake in the future.

## If Things Get Worse
What to do if the fix doesn't work (nuclear option).

Be reassuring - most git mistakes are recoverable."""

                result = call_ai(system, f"Fix this git problem: {desc}")

                st.markdown("#### Git Fix")
                st.markdown(result)

# ==========================================================
# TAB 13: Algorithm Visualizer
# ==========================================================
with tab13:
    st.markdown("### Algorithm Visualizer")
    st.markdown("See how algorithms work step by step with visual explanations.")

    algo_tabs = st.tabs(["Step-by-Step", "Compare Algorithms", "Complexity Analyzer"])

    with algo_tabs[0]:
        st.markdown("#### Step-by-Step Visualization")

        algo_category = st.selectbox(
            "Category:",
            ["Sorting", "Searching", "Graph", "Dynamic Programming", "Tree", "String", "Other"],
            key="algo_cat"
        )

        algo_map = {
            "Sorting": ["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Heap Sort", "Radix Sort", "Counting Sort"],
            "Searching": ["Linear Search", "Binary Search", "Jump Search", "Interpolation Search", "BFS", "DFS"],
            "Graph": ["Dijkstra's Algorithm", "BFS Traversal", "DFS Traversal", "Kruskal's MST", "Prim's MST", "Topological Sort", "A* Search"],
            "Dynamic Programming": ["Fibonacci", "Knapsack Problem", "Longest Common Subsequence", "Coin Change", "Edit Distance", "Matrix Chain Multiplication"],
            "Tree": ["Binary Search Tree Insert", "BST Search", "AVL Tree Rotation", "Tree Traversals (In/Pre/Post)", "Heap Insert/Extract"],
            "String": ["KMP Pattern Matching", "Rabin-Karp", "Trie Operations", "Longest Palindrome Substring"],
            "Other": ["Hash Table Operations", "Stack Operations", "Queue Operations", "Linked List Operations"]
        }

        algorithm = st.selectbox("Algorithm:", algo_map.get(algo_category, []), key="algo_select")

        col1, col2 = st.columns(2)
        with col1:
            algo_lang = st.selectbox("Show code in:", ["Python", "JavaScript", "Java", "C++", "Go"], key="algo_lang")
        with col2:
            algo_input = st.text_input(
                "Custom input (optional):",
                placeholder="e.g., [5, 3, 8, 1, 9, 2] for sorting",
                key="algo_input"
            )

        if st.button("Visualize Algorithm", type="primary", key="algo_btn"):
            with st.spinner("Generating step-by-step visualization..."):
                input_hint = f"\nUse this input data: {algo_input}" if algo_input else "\nUse a small example input (5-8 elements for sorting, small graph for graph algorithms)."

                system = f"""You are an algorithm teacher. Explain {algorithm} with a detailed step-by-step visualization.

Your response MUST include:

## {algorithm}

### How It Works
Explain the algorithm in 3-4 simple sentences. Use an analogy if possible.

### Time & Space Complexity
| Case | Time | Space |
|------|------|-------|
| Best | O(?) | O(?) |
| Average | O(?) | O(?) |
| Worst | O(?) | O(?) |

### Step-by-Step Walkthrough
{input_hint}
Show EVERY step of the algorithm execution:

**Step 1:** [Show the state of the data]
- What's happening: [explanation]
- Comparing/swapping/visiting: [details]

**Step 2:** [Updated state]
...continue for all steps...

**Final Result:** [The output]

### Implementation
```{algo_lang.lower()}
[Complete, clean implementation with comments]
```

### When to Use
- Best for: [use cases]
- Avoid when: [limitations]
- Alternatives: [better options in some cases]

Make the step-by-step VERY detailed - show the array/data state at each step."""

                result = call_ai(system, f"Visualize {algorithm} step by step", max_tokens=4000)

                st.markdown("#### Algorithm Visualization")
                st.markdown(result)

                st.session_state.history.append({"type": "Algorithm", "lang": algo_lang, "prompt": algorithm})

    with algo_tabs[1]:
        st.markdown("#### Compare Algorithms")

        compare_cat = st.selectbox(
            "Compare category:",
            ["Sorting Algorithms", "Searching Algorithms", "Graph Algorithms", "Custom Comparison"],
            key="compare_cat"
        )

        if compare_cat == "Custom Comparison":
            compare_input = st.text_input("Enter algorithms to compare (comma-separated):", placeholder="e.g., Quick Sort, Merge Sort, Heap Sort", key="compare_input")
        else:
            compare_input = compare_cat

        if st.button("Compare", type="primary", key="compare_btn"):
            with st.spinner("Generating comparison..."):
                system = """You are an algorithm expert. Create a comprehensive comparison.

Your response MUST include:

## Algorithm Comparison

### Comparison Table
| Algorithm | Best Time | Avg Time | Worst Time | Space | Stable? | In-Place? |
|-----------|-----------|----------|------------|-------|---------|-----------|
| ... | ... | ... | ... | ... | ... | ... |

### Detailed Analysis
For each algorithm, explain in 2-3 sentences when it's the best choice.

### Decision Guide
- Use [Algorithm A] when: [scenario]
- Use [Algorithm B] when: [scenario]
...

### Performance Ranking by Scenario
| Scenario | Best Choice | Why |
|----------|-------------|-----|
| Small dataset (<100) | ... | ... |
| Large dataset (>10K) | ... | ... |
| Nearly sorted data | ... | ... |
| Random data | ... | ... |
| Memory constrained | ... | ... |

### Key Takeaway
One paragraph summary of which to use and when."""

                result = call_ai(system, f"Compare: {compare_input}", max_tokens=3000)

                st.markdown("#### Comparison")
                st.markdown(result)

    with algo_tabs[2]:
        st.markdown("#### Complexity Analyzer")
        st.markdown("Paste code and get Big-O analysis.")

        complexity_code = st.text_area(
            "Paste code to analyze:",
            placeholder="Paste any function/algorithm code...",
            height=200,
            key="complexity_code"
        )

        if complexity_code and st.button("Analyze Complexity", type="primary", key="complexity_btn"):
            with st.spinner("Analyzing complexity..."):
                system = """You are a complexity analysis expert. Analyze the time and space complexity.

Your response MUST include:

## Complexity Analysis

### Time Complexity
- **Best Case:** O(?) - When does this happen?
- **Average Case:** O(?) - Typical scenario
- **Worst Case:** O(?) - When does this happen?

### Space Complexity
- O(?) - Explain what uses the memory

### Line-by-Line Analysis
Go through the code and identify:
- Which loops contribute to complexity
- Any recursive calls and their impact
- Hidden complexity (built-in functions, sorting, etc.)

### Complexity Breakdown

Line X: O(?) - explanation
Line Y: O(?) - explanation
Combined: O(?) because [reason]

### Can It Be Improved?
- Current: O(?)
- Optimal: O(?) - if improvement is possible
- How: Brief description of better approach

### Visual Growth Rate
Show how the algorithm scales:
| n | Operations (approx) |
|---|---------------------|
| 10 | ? |
| 100 | ? |
| 1,000 | ? |
| 10,000 | ? |
| 100,000 | ? |"""

                result = call_ai(system, f"Analyze the complexity of:\n```\n{complexity_code}\n```", max_tokens=3000)

                st.markdown("#### Complexity Report")
                st.markdown(result)

# ==========================================================
# TAB 14: Design Patterns
# ==========================================================
with tab14:
    st.markdown("### Design Pattern Suggester")
    st.markdown("Describe your problem. Get the right design pattern with implementation.")

    pattern_tabs = st.tabs(["Suggest Pattern", "Pattern Catalog", "Refactor to Pattern"])

    with pattern_tabs[0]:
        st.markdown("#### Get Pattern Recommendation")

        problem_desc = st.text_area(
            "Describe your problem:",
            placeholder="Examples:\n- I need to create objects without specifying exact classes\n- I want to notify multiple components when data changes\n- I need to add behavior to objects dynamically without inheritance\n- I want to ensure only one database connection exists\n- I need to support undo/redo operations",
            height=120,
            key="pattern_desc"
        )

        pattern_lang = st.selectbox("Language:", ["Python", "JavaScript", "Java", "C++", "TypeScript", "Go", "C#"], key="pattern_lang")

        if problem_desc and st.button("Suggest Pattern", type="primary", key="pattern_btn"):
            with st.spinner("Analyzing your problem..."):
                system = f"""You are a software architecture expert. Recommend the best design pattern.

Your response MUST include:

## Recommended Pattern: [Name]
**Category:** Creational / Structural / Behavioral

### Why This Pattern?
Explain why this pattern fits the described problem (2-3 sentences).

### How It Works
Simple explanation of the pattern using a real-world analogy.

### UML Structure (Text)
Show the class/interface relationships:

Interface/AbstractClass
|-- ConcreteClassA
|-- ConcreteClassB
Client --> Interface

### Implementation
```{pattern_lang.lower()}
[Complete, runnable implementation with clear class names related to the user's problem]
```

### Usage Example
```{pattern_lang.lower()}
[Show how to use the pattern - client code]
```

### Pros & Cons
**Pros:**
- ...

**Cons:**
- ...

### Alternative Patterns
If this isn't quite right, consider:
- [Alternative 1] - when to use instead
- [Alternative 2] - when to use instead

Make the implementation specific to their problem, not generic."""

                result = call_ai(system, f"Problem: {problem_desc}", max_tokens=4000)

                st.markdown("#### Pattern Recommendation")
                st.markdown(result)

                st.session_state.history.append({"type": "Pattern", "lang": pattern_lang, "prompt": problem_desc[:100]})

    with pattern_tabs[1]:
        st.markdown("#### Design Pattern Catalog")

        pattern_category = st.selectbox(
            "Category:",
            ["Creational Patterns", "Structural Patterns", "Behavioral Patterns"],
            key="catalog_cat"
        )

        pattern_map = {
            "Creational Patterns": ["Singleton", "Factory Method", "Abstract Factory", "Builder", "Prototype"],
            "Structural Patterns": ["Adapter", "Bridge", "Composite", "Decorator", "Facade", "Flyweight", "Proxy"],
            "Behavioral Patterns": ["Observer", "Strategy", "Command", "State", "Template Method", "Iterator", "Mediator", "Chain of Responsibility", "Visitor"]
        }

        selected_pattern = st.selectbox("Pattern:", pattern_map[pattern_category], key="catalog_pattern")
        catalog_lang = st.selectbox("Language:", ["Python", "JavaScript", "Java", "C++", "TypeScript"], key="catalog_lang")

        if st.button("Show Pattern", type="primary", key="catalog_btn"):
            with st.spinner("Generating pattern details..."):
                system = f"""You are a design patterns expert. Explain the {selected_pattern} pattern.

Your response MUST include:

## {selected_pattern} Pattern
**Category:** {pattern_category}

### Intent
What problem does this pattern solve? (2 sentences)

### Real-World Analogy
A simple analogy that makes the pattern click.

### Structure
[Text-based class diagram showing relationships]

### Implementation
```{catalog_lang.lower()}
[Complete, clean implementation with realistic class names]
```

### Usage
```{catalog_lang.lower()}
[Client code showing how to use the pattern]
```

### When to Use
- Scenario 1
- Scenario 2
- Scenario 3

### When NOT to Use
- Anti-pattern scenario

### Related Patterns
- Often used with: [patterns]
- Alternative to: [patterns]"""

                result = call_ai(system, f"Explain the {selected_pattern} pattern in {catalog_lang}", max_tokens=3000)

                st.markdown(f"#### {selected_pattern} Pattern")
                st.markdown(result)

    with pattern_tabs[2]:
        st.markdown("#### Refactor to Pattern")
        st.markdown("Paste messy code. Get it refactored using the right design pattern.")

        refactor_code = st.text_area(
            "Paste code to refactor:",
            placeholder="Paste code that could benefit from a design pattern...",
            height=250,
            key="refactor_code"
        )

        refactor_lang = st.selectbox("Language:", ["Auto-detect"] + ["Python", "JavaScript", "Java", "C++", "TypeScript"], key="refactor_lang")

        if refactor_code and st.button("Refactor", type="primary", key="refactor_btn"):
            with st.spinner("Analyzing and refactoring..."):
                system = """You are a refactoring expert. Identify code smells and apply appropriate design patterns.

Your response MUST include:

## Code Smells Found
List the problems in the current code.

## Recommended Pattern: [Name]
Why this pattern fixes the identified issues.

## Refactored Code
[Complete refactored code using the design pattern]

## What Changed
- Before: [how it worked]
- After: [how it works now]
- Benefit: [why it's better]

## Before vs After Comparison
| Aspect | Before | After |
|--------|--------|-------|
| Extensibility | ... | ... |
| Testability | ... | ... |
| Readability | ... | ... |
| Coupling | ... | ... |"""

                result = call_ai(system, f"Refactor this code:\n```\n{refactor_code}\n```", max_tokens=4000)

                st.markdown("#### Refactored Code")
                st.markdown(result)

# ==========================================================
# TAB 15: Code Diff
# ==========================================================
with tab15:
    st.markdown("### Code Diff & Compare")
    st.markdown("Compare two code versions. See differences highlighted.")

    diff_tabs = st.tabs(["Visual Diff", "AI Diff Analysis"])

    with diff_tabs[0]:
        st.markdown("#### Side-by-Side Comparison")

        col1, col2 = st.columns(2)
        with col1:
            code_v1 = st.text_area("Version 1 (Original):", height=300, placeholder="Paste original code...", key="diff_v1")
        with col2:
            code_v2 = st.text_area("Version 2 (Modified):", height=300, placeholder="Paste modified code...", key="diff_v2")

        if code_v1 and code_v2 and st.button("Compare Code", type="primary", key="diff_btn"):
            import difflib

            v1_lines = code_v1.splitlines()
            v2_lines = code_v2.splitlines()

            # Generate unified diff
            diff = list(difflib.unified_diff(v1_lines, v2_lines, fromfile="Version 1", tofile="Version 2", lineterm=""))

            if len(diff) == 0:
                st.success("No differences found - the code is identical!")
            else:
                # Stats
                added = sum(1 for line in diff if line.startswith("+") and not line.startswith("+++"))
                removed = sum(1 for line in diff if line.startswith("-") and not line.startswith("---"))
                changed_lines = max(added, removed)

                c1, c2, c3 = st.columns(3)
                with c1:
                    st.metric("Lines Added", f"+{added}", delta=f"{added}", delta_color="normal")
                with c2:
                    st.metric("Lines Removed", f"-{removed}", delta=f"-{removed}", delta_color="inverse")
                with c3:
                    st.metric("Total Changes", changed_lines)

                st.markdown("#### Diff Output")
                diff_text = "\n".join(diff)
                st.code(diff_text, language="diff")

                # Side by side with highlighting
                st.markdown("#### Side-by-Side View")
                matcher = difflib.SequenceMatcher(None, v1_lines, v2_lines)

                html_rows = []
                for tag, i1, i2, j1, j2 in matcher.get_opcodes():
                    if tag == "equal":
                        for line in v1_lines[i1:i2]:
                            html_rows.append(f'<tr><td style="padding:2px 8px;font-family:monospace;font-size:13px;white-space:pre-wrap;">{line}</td><td style="padding:2px 8px;font-family:monospace;font-size:13px;white-space:pre-wrap;">{line}</td></tr>')
                    elif tag == "replace":
                        max_len = max(i2 - i1, j2 - j1)
                        for k in range(max_len):
                            left = v1_lines[i1 + k] if i1 + k < i2 else ""
                            right = v2_lines[j1 + k] if j1 + k < j2 else ""
                            html_rows.append(f'<tr><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#FECACA;white-space:pre-wrap;">{left}</td><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#BBF7D0;white-space:pre-wrap;">{right}</td></tr>')
                    elif tag == "delete":
                        for line in v1_lines[i1:i2]:
                            html_rows.append(f'<tr><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#FECACA;white-space:pre-wrap;">{line}</td><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#F3F4F6;"></td></tr>')
                    elif tag == "insert":
                        for line in v2_lines[j1:j2]:
                            html_rows.append(f'<tr><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#F3F4F6;"></td><td style="padding:2px 8px;font-family:monospace;font-size:13px;background:#BBF7D0;white-space:pre-wrap;">{line}</td></tr>')

                html = f'''<table style="width:100%;border-collapse:collapse;border:1px solid #E5E7EB;">
                <thead><tr><th style="padding:8px;background:#F9FAFB;border:1px solid #E5E7EB;width:50%;">Version 1 (Original)</th><th style="padding:8px;background:#F9FAFB;border:1px solid #E5E7EB;width:50%;">Version 2 (Modified)</th></tr></thead>
                <tbody>{"".join(html_rows)}</tbody></table>'''

                st.markdown(html, unsafe_allow_html=True)

    with diff_tabs[1]:
        st.markdown("#### AI Diff Analysis")
        st.markdown("Let AI explain the differences between two code versions.")

        col1, col2 = st.columns(2)
        with col1:
            ai_v1 = st.text_area("Version 1:", height=250, placeholder="Original code...", key="ai_diff_v1")
        with col2:
            ai_v2 = st.text_area("Version 2:", height=250, placeholder="Modified code...", key="ai_diff_v2")

        if ai_v1 and ai_v2 and st.button("Analyze Differences", type="primary", key="ai_diff_btn"):
            with st.spinner("AI analyzing differences..."):
                system = """You are a senior code reviewer. Analyze the differences between two code versions.

Your response MUST include:

## Summary of Changes
What was changed in 2-3 sentences.

## Detailed Changes
For each change:
- **What:** What was modified
- **Why (likely):** Why this change was probably made
- **Impact:** How it affects functionality/performance/readability

## Risk Assessment
| Change | Risk Level | Reason |
|--------|-----------|--------|
| ... | Low/Medium/High | ... |

## Is Version 2 Better?
Overall assessment: Is the new version an improvement? Why or why not?

## Suggestions
Any additional improvements that could be made to Version 2.

Be specific - reference actual line changes."""

                result = call_ai(system, f"Version 1:\n```\n{ai_v1}\n```\n\nVersion 2:\n```\n{ai_v2}\n```", max_tokens=3000)

                st.markdown("#### AI Analysis")
                st.markdown(result)

                st.session_state.history.append({"type": "Diff", "lang": "Analysis", "prompt": "Code comparison"})

# ==========================================================
# TAB 16: Code Playground
# ==========================================================
with tab16:
    st.markdown("### Code Playground")
    st.markdown("Write and run Python code directly in the browser.")

    # Snippets dictionary (must be defined before use)
    snippets = {
        "Hello World": 'print("Hello, World!")',
        "Fibonacci": 'def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        print(a, end=" ")\n        a, b = b, a + b\n\nfib(10)',
        "List Ops": 'nums = [1, 2, 3, 4, 5]\nprint(f"Sum: {sum(nums)}")\nprint(f"Squared: {[x**2 for x in nums]}")\nprint(f"Evens: {[x for x in nums if x%2==0]}")',
        "Dictionary": 'student = {"name": "Aswin", "age": 28, "skills": ["Python", "SQL", "AI"]}\nfor key, val in student.items():\n    print(f"{key}: {val}")'
    }

    # Check if a snippet was selected
    default_code = '''# Welcome to CodeCraft AI Playground!
# Write Python code here and click "Run Code"

def greet(name):
    return f"Hello, {name}! Welcome to CodeCraft AI."

# Test the function
print(greet("Aswin"))

# Try some data analysis
numbers = [23, 45, 12, 67, 34, 89, 11, 56]
print(f"Numbers: {numbers}")
print(f"Sum: {sum(numbers)}")
print(f"Average: {sum(numbers)/len(numbers):.2f}")
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Sorted: {sorted(numbers)}")
'''

    

    playground_code = st.text_area(
        "Write your Python code:",
        value=default_code,
        height=350,
        key="playground_code"
    )

    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        run_btn = st.button("Run Code", type="primary", key="run_playground")
    with col2:
        clear_btn = st.button("Clear Output", key="clear_playground")

    if run_btn:
        st.markdown("#### Output")
        import io
        import sys
        import traceback

        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = io.StringIO()
        sys.stderr = io.StringIO()

        try:
            exec_globals = {"__builtins__": __builtins__}
            exec(playground_code, exec_globals)

            output = sys.stdout.getvalue()
            errors = sys.stderr.getvalue()

            if output:
                st.code(output, language="text")
            if errors:
                st.warning("Warnings:")
                st.code(errors, language="text")
            if not output and not errors:
                st.info("Code executed successfully (no output).")

        except Exception as e:
            error_msg = traceback.format_exc()
            st.error("Error:")
            st.code(error_msg, language="text")
            st.session_state.last_error = error_msg
            st.session_state.last_error_code = playground_code

        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

    # Fix with AI button (outside the run block)
    if "last_error" in st.session_state and st.session_state.last_error:
        if st.button("Fix with AI", type="secondary", key="fix_playground", use_container_width=True):
            with st.spinner("AI analyzing and fixing..."):
                system = "You are a Python debugger. Show the fixed code and explain what was wrong in 2-3 sentences."
                result = call_ai(system, f"Code:\n```python\n{st.session_state.last_error_code}\n```\n\nError:\n```\n{st.session_state.last_error}\n```")
                st.markdown("#### AI Fix")
                st.markdown(result)
                st.session_state.last_error = None

    # Quick snippets
    st.markdown("---")
    st.markdown("#### Quick Snippets")
    st.markdown("Copy a snippet below and paste it in the code editor above.")

    snippet_cols = st.columns(4)
    for i, (name, code) in enumerate(snippets.items()):
        with snippet_cols[i]:
            st.markdown(f"**{name}**")
            st.code(code, language="python")



