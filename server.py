import os
import json

from http.server import HTTPServer, SimpleHTTPRequestHandler
from analyzer import analyze_resume


# Make sure the server runs from the project folder
os.chdir(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


class ResumeAnalyzerServer(SimpleHTTPRequestHandler):

    def do_POST(self):

        # Only allow /analyze
        if self.path != "/analyze":

            self.send_error(
                404,
                "Not Found"
            )

            return

        try:

            # Get content length
            content_length = int(
                self.headers.get(
                    "Content-Length",
                    0
                )
            )

            # Read request data
            data = self.rfile.read(
                content_length
            )

            # Convert JSON data to Python dictionary
            request_data = json.loads(
                data.decode("utf-8")
            )

            # Get job description
            job_description = request_data.get(
                "job_description",
                ""
            )

            # Get uploaded resumes
            resumes = request_data.get(
                "resumes",
                []
            )

            results = []

            # Analyze each resume
            for resume_data in resumes:

                filename = resume_data.get(
                    "filename",
                    "Unknown"
                )

                resume_text = resume_data.get(
                    "text",
                    ""
                )

                print(
                    "Analyzing:",
                    filename
                )

                # Analyze resume
                result = analyze_resume(
                    job_description,
                    resume_text
                )

                # Add filename
                result["filename"] = filename

                # Add result to list
                results.append(result)

            # Sort resumes by overall score
            results.sort(
                key=lambda x: x.get(
                    "overall_score",
                    0
                ),
                reverse=True
            )

            # Add ranking
            for index, result in enumerate(
                results,
                start=1
            ):

                result["rank"] = index

            # Prepare response
            response = json.dumps(
                {
                    "results": results
                }
            )

            response_bytes = response.encode(
                "utf-8"
            )

            # Send successful response
            self.send_response(200)

            self.send_header(
                "Content-Type",
                "application/json"
            )

            self.send_header(
                "Content-Length",
                str(len(response_bytes))
            )

            self.end_headers()

            self.wfile.write(
                response_bytes
            )

            print(
                "Analysis completed!"
            )

        except Exception as error:

            print(
                "ERROR:",
                error
            )

            # Create error response
            response = json.dumps(
                {
                    "error": str(error)
                }
            )

            response_bytes = response.encode(
                "utf-8"
            )

            self.send_response(500)

            self.send_header(
                "Content-Type",
                "application/json"
            )

            self.send_header(
                "Content-Length",
                str(len(response_bytes))
            )

            self.end_headers()

            self.wfile.write(
                response_bytes
            )


# ===================================
# START SERVER
# ===================================

server = HTTPServer(
    (
        "localhost",
        8001
    ),
    ResumeAnalyzerServer
)


print("===================================")
print("     INTELLIGENT RESUME ANALYZER")
print("===================================")
print("Server running at:")
print("http://localhost:8001/web/")
print("===================================")


# Keep server running
server.serve_forever()
