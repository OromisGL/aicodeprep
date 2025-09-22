from pygments import highlight
from pygments.lexers import guess_lexer_for_filename, TextLexer
from pygments.formatters import HtmlFormatter
from html import escape
from typing import List, Tuple
import logging

"""_summary_
    A new File for new functions. 
"""

def process_files_to_html(filtered_files: List[Tuple[str, str]], output_file: str, style = "default") -> int:
    """Creates html File with code highlighting using the pygments libary."""
    fmt = HtmlFormatter(noclasses=True, linenos="table", nowrap=False, style=style)
    try:
        with open(output_file, "w", encoding="utf-8") as outfile:
            # Writing basic html 
            outfile.write(
                "<!doctype html><html><head><meta charset='utf-8'>"
                "<title>Code-Collection</title>"
                "<style>"
                "body{margin:24px;font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}"
                "h1{font-size:28px;margin:0 0 16px}"
                "h2{font-size:18px;margin:24px 0 8px;word-break:break-all}"
                ".codeblock{margin:8px 0 24px}"
                "table{border-collapse:collapse;width:100%}"
                "td.linenos{vertical-align:top;padding-right:8px;user-select:none;opacity:.6}"
                "pre{margin:0;white-space:pre}"
                "</style></head><body>"
                "<h1>Code-Sammlung</h1>"
            )

            count = 0
            for file_path, relative_path in filtered_files:
                try:
                    with open(file_path, "r", encoding="utf-8", errors="replace") as infile:
                        # small peek to not look at the howl file 
                        peek = infile.read(8192)
                        infile.seek(0)
                        try:
                            lexer = guess_lexer_for_filename(file_path, peek)
                        except Exception:
                            lexer = TextLexer()

                        code_text = infile.read()

                    # File specific part
                    outfile.write(f"<h2>{escape(relative_path)}</h2>")
                    outfile.write("<div class='codeblock'>")
                    highlight(code_text, lexer, fmt, outfile)
                    outfile.write("</div>")

                    logging.info("Processed: %s", relative_path)
                    count += 1
                except Exception as e:
                    logging.error("Error processing %s: %s", file_path, e)

            # End the html file 
            outfile.write("</body></html>")
            return count

    except Exception as e:
        logging.error("Error writing to output file: %s", e)
        return 0
