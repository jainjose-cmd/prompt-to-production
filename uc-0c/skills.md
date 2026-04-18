skills:
  - name: load_dataset
    description: reads a budget CSV, validates columns, and reports any missing cells directly mapping null causes before making data calculations.
    input: CSV dataset filepath pointing to the ward budget.
    output: Parsed dictionaries representing rows to iterate.
    error_handling: Halts if input stream is completely corrupted, otherwise passes nulls properly marked to the computation engine.

  - name: compute_growth
    description: isolates data by ward+category to compute strict MoM/YoY growth strings revealing the math formula appended.
    input: Parsed row items alongside isolated ward, category, and growth_type context.
    output: Rendered table of output matching specific periods.
    error_handling: Explicitly throws a REFUSAL template if parameters are ambiguous or missing (e.g., aggregation attempted silently).
