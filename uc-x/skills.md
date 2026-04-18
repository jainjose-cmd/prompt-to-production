skills:
  - name: retrieve_documents
    description: Loads policy files into memory and indexes them rigidly by document name and clause numbers.
    input: filepaths to txt documents.
    output: structured text indexes associated tightly with their document origin domain.
    error_handling: Handles IO errors if dependencies are missing.

  - name: answer_question
    description: matches an input query against indexed policy data safely without blending domains.
    input: Question string.
    output: Answer string with strict citations or the exact refusal template string.
    error_handling: If parameters lie between split text constraints resulting in ambiguity, directly triggers the refusal template.
