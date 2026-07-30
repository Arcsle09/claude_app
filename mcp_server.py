from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc
@mcp.tool(name="read_doc_contents",
          description="Read the contents of a document and return it as a string.")

def read_document(doc_id: str = Field(description="The ID of the document to read")) -> str:
    """
    Read the contents of a document and return it as a string.
    """
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    return docs[doc_id]
    
# TODO: Write a tool to edit a doc
@mcp.tool(name="edit_document",
          description="Edit the document by replacing s string with a new string.")

def edit_document(doc_id:str=Field(description="ID of the document to edit"),
                  old_str:str=Field(description="The string to be replaced"),
                  new_str:str=Field(description="The string to replace with")) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
    return docs[doc_id]



# TODO: Write a resource to return all doc id's
@mcp.resource("docs://documents",
              mime_type="application/json")

def list_docs() -> list[str]:
    """
    Return a list of all document IDs.
    """
    return list(docs.keys())


# TODO: Write a resource to return the contents of a particular doc
@mcp.resource("docs://documents/{doc_id}",
              mime_type="text/plain")

def fetch_doc(doc_id: str) -> str:
    """
    Return the contents of a specific document.
    """
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    return docs[doc_id]

# TODO: Write a prompt to rewrite a doc in markdown format

@mcp.prompt(name="format",
            description = "Rewrites the contents of the document in markdown format.")

def format_document(doc_id: str = Field(description="The ID of the document to format")) -> list[base.Message]:
    
    if doc_id not in docs:
            raise ValueError(f"Document with ID '{doc_id}' not found.")
    
    prompt = f"""
            Your goal is to reformat a documement in markdown syntax.
            
            the id of the document that needs reformatting is:
            <document_id>{doc_id}</document_id>
            
            Add in headers, bullet points, tables, etc as necessary.
            Use the `edit_document` tool to make any changes to the document.
            
            """
    
    return [base.UserMessage(prompt)]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
