The answer key is @"Hand-Checked Loan Terms Answer Key (20 Agreements).csv" , 20 rows, checked by hand. My pydantic model must accept every row in it.

borrower as required text, the commitment amount as whole number above 0, maturity date as as required datetime.

margin type is required string of either "grid" or "flat". Splitting it by margin type, flat needs a positive bps number and grid needs a non-empty list of threshold and rate pairs, and only either one gets filled.

max leverage ratio and min interest coverage ratio are optional positive floats.

write the pydantic model with the rules provided into a python script file, and make note of the choices in a reference documentation.

Load all 20 rows through the model, then print how many passed and list any that failed with the reason.

reply in the form of short list of facts provided, actions taken, and assumptions/decisions made