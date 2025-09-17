Gen AI Powered Financial Assistant
Project Overview:
Objective: To design a Gen AI-powered assistant that provides personalized financial insights and suggestions based on user prompts and their available financial data.
Features:
•	Interpret and handle the natural language queries from user.
•	Analyzes the available transaction data of user.
•	AI provides personalized financial summaries, insights and spending tips.
•	Web based availability for the AI assistant
Deliverables: 
•	User Stories: 5 user stories using 3C format which reflect life use cases covering roles like customer, developer, accountant and analyst. 
•	Test Cases: Each user story having 4 detailed test cases and one of each being negative.
•	Version Control: The source code for AI assistant is maintained on a GitHub repository. 
•	Documentation: The entire documentation for the project has been kept README file covering project overview, user stories with test cases, learnings and challenges.
Learnings:
•	Agile documentation by writing the structured uses stories in 3C format and with appropriate test cases.
•	To design basic REST APIs using the Flask framework in Python, and to use Pandas for data analysis and manipulation.
•	Integration of LLM model like Gemini, Open AI etc. in our own application.
•	Better understanding of the working and differences of various LLM models available in the market.
Challenges: 
•	To understand the agile documentation method of creating user stories with test cases.
•	Learning to use flask framework to create api’s and designing a basic UI to access our assistant.
•	Choosing and integrating a suitable AI model (Gemini, OpenAI, Azure) that gives accuracy & performance, and also cost effective was a key challenge.
•	Handling some of the ambiguous or unclear queries from the user.



User Stores and test cases:

User Story 1: Customer Spending Summary
Card: As a customer, I want to see the analysis and summary of the spending’s across different 	categories, so that I can better track and manage my expenses.
Conversation: The customer must receive the output from AI upon asking about the spending’s,
•	If I ask “Total amount spent on travelling?” the AI assistant should calculate all transactions under the category "Travelling" and return the exact sum.
•	If I ask a time-specific query (e.g., “in last month”), the AI should filter transactions accordingly.
Confirmation: System must display the correct result on the UI clearly and the system must handle the invalid data or categories.
Test Cases:
Test ID: TC-1.1
Description: Find total spending in a valid category for a specific month
Preconditions: Valid transaction data available
Test Steps: The customer must provide query like, “How much money is spent on transportation in last month?”
Expected Output: System returns correct total amount spent on transportation
Actual output:

Test ID: TC-1.2
Description: Compare the expenses based on the available data.
Preconditions: Valid transaction data available
Test Steps: The customer must provide query like, “Compare food expenses in last two months?”
Expected Output: System returns correct comparison of food expenses in last two months.
Actual output:

Test ID: TC-1.3
Description: Handle unclear queries
Preconditions: Valid transaction data available
Test Steps: The customer must provide query like, “How much money is spent?”
Expected Output: The system asks for clarification. 
Actual output:

Test ID: TC-1.4 (Negative)
Description: Handle invalid time period in query
Preconditions: Valid transaction data available
Test Steps: The customer must provide correct query, “How much money is spent in 14th month?”
Expected Output: The System returns a friendly error like "Invalid month".
Actual output:


User Story 2: Customer asking for financial tips
Card: As a customer, I want the AI to give me financial tips based on my spending pattern so that I can save better.
Conversation: The customer must receive the saving tips from AI upon analyzing the spending’s,
•	If I ask “Any saving tips for food expenses?” the AI assistant must analyze my spending and provide relevant, practical saving tips.
•	If I ask something irrelevant (e.g., “Tell me about space travel”), the AI should politely respond that it only provides financial-related assistance.
Confirmation: The system must provide financial saving tips that are relevant, practical, and personalized based on the available data.

Test Cases:
Test ID: TC-2.1
Description: Asking for saving tips after high Food expenses
Preconditions: Valid transaction data must be available where more money spent on food
Test Steps: The customer must provide query like, “Give me savings tips based on my spending’s?”
Expected Output: System returns practical tips such as “Reduce eating out, plan meals at home, track weekly grocery spending.”
Actual output:

Test ID: TC-2.2
Description: Request for budgeting tips across multiple categories
Preconditions: Valid transaction data with multi category expenses.
Test Steps: The customer must provide query like, “How can I manage my monthly budget better?”
Expected Output: System provides budgeting strategies like “Set category limits, prioritize essentials, track weekly expenses…etc.”
Actual output:
Test ID: TC-2.3
Description: Asking for suggestions on entertainment-related spending
Preconditions: Valid transaction data with multi category expenses.
Test Steps: The customer must provide query like, “Any advices for entertainment like movies…etc related expenses?”
Expected Output: System provides relevant suggestions such as “Set a monthly cap on entertainment, prefer free/low-cost activities..etc.”
Actual output:

Test ID: TC-2.4 (Negative)
Description: Asking an non-financial query
Preconditions: Valid transaction data available
Test Steps: The customer puts a query like, “How is life in Chennai?”
Expected Output: The System returns a friendly error message like "Invalid query and asks for finance related queries only".
Actual output:


User Story 3: Analyst reviewing the Spending trends
Card: As an analyst, I want to see spending trends over time, so that I can understand customer financial behavior and spending patterns.
Conversation: The analyst must receive the output from AI upon analyzing the spending’s,
•	If I ask “Which month had the highest Entertainment spending?” the AI should identify the correct peak month.
•	If no data exists for a category, the system should respond with a friendly message like “No data found for this category.”
Confirmation: The system must correctly summarize spending trends, identify peak spending months, and compare expenses across categories accurately.

Test Cases:
Test ID: TC-3.1
Description: Spending trend for a category over a period
Test Steps: The analyst must ask like, “Show me the spending trend for last 2 months for transportation?”
Expected Output: System returns a month-wise trend graph or table for transportation expenses.
Actual output:

Test ID: TC-3.2
Description: Compare expenses between categories.
Preconditions: Valid transaction data with multi category expenses.
Test Steps: The analyst must ask a query like, “Trend comparison Food vs Travel?”
Expected Output: System returns a comparison of spending trends for Food and Travel.
Actual output:

Test ID: TC-3.3
Description: Identify peak spending month
Preconditions: Transaction data must be of multiple months.
Test Steps: The customer must provide query like, “Identify the month having highest expenses?”
Expected Output: System correctly identifies and displays the month with maximum spending.
Actual output:

Test ID: TC-3.4 (Negative)
Description: Asking for spending trend in a category not present in data
Preconditions: Transaction data must not have trips based expenses
Test Steps: The analyst must ask, “Show me trend for Crypto expenses?”
Expected Output: System returns a friendly message like “No expenses found related to crypto.”
Actual output:


User Story 4: Developer reviewing the technical working
Card: As a developer, I want proper system operations and error handling, so that I can debug issues and ensure smooth functioning of the AI assistant.
Conversation: The analyst must review the functioning of the system,
•	If a user submits an empty prompt, the system should return “Please enter your prompt.”
•	If the transactions CSV file is missing, the system should handle the error gracefully without crashing.
Confirmation: System must handle all the errors and show the proper output based on the provided prompt

Test Cases:
Test ID: TC-4.1
Description: Providing an empty prompt
Preconditions: System must be running with proper transaction data 
Test Steps: The user must pass an empty query
Expected Output: The System must handle the error and display a friendly message like “Please enter your prompt”.
Actual output:

Test ID: TC-4.2
Description: Missing transaction data.
Preconditions: The transaction file must not be available.
Test Steps: The user must ask for any queries 
Expected Output: The System must handle the error and display a friendly message like “The transaction data is not available".
Actual output:

Test ID: TC-4.3
Description: Handling large queries
Preconditions: System must be running with proper transaction data.
Test Steps: The user must provide query a large query above the limit.
Expected Output: The System must handle the error and display a friendly message like “The query is too long. Please shorten your query and try again.”
Actual output:

Test ID: TC-4.4 (Negative)
Description: Queries upon completing the token limit.
Preconditions: System must be running with proper transaction data and token quota for the AI model must be met.
Test Steps: The user must ask for any queries
Expected Output: System should return a message like, “Token limit reached. Please try again later or refine your query.”
Actual output:


User Story 5: Accountant
Card: As an accountant, I want to validate and cross-check categorized spending from transaction data, so that I can ensure financial accuracy.
Conversation: The account must validate expenses based transaction data,
•	If I ask “List all transactions above ₹100 related Entertainment”, the system should filter and return matching entries.
•	If I ask “Verify if any Transportation spending totals ₹200”, the system should compare and return true/false. 
Confirmation: System must correctly calculate the expenses based on the queries.
Test Cases:
Test ID: TC-5.1
Description: Validate total spending for Food category
Preconditions: Valid transaction data available with food related expenses
Test Steps: The accountant asks, “What is the total of all expenses related to Food?”
Expected Output: System returns the correct sum of Food transactions.
Actual output:

Test ID: TC-5.2
Description: Filter transactions above ₹100 in Entertainment
Preconditions: Transaction data with at least one entertainment like movies…etc. entry > ₹100 exists
Test Steps: The accountant asks, “List all transactions above 100 in Entertainment?”
Expected Output: System returns only those Entertainment related transactions > ₹100.
Actual output:

Test ID: TC-5.3
Description: Verify total in Transportation equals a given value
Preconditions: Valid transaction data available with Transportation category expenses
Test Steps: The accountant asks, “Verify if Transportation category totals 200 or above?”
Expected Output: The System responds with correct answer depending on actual total
Actual output:

Test ID: TC-5.4 (Negative)
Description: Request total for a non-existent category
Preconditions: No such category in transaction data
Test Steps: The accountant asks, “What is the total of Medical Insurance?”
Expected Output: The System returns a friendly message like “No such category found".
Actual output:

