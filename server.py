import os
import json

from http.server import (
    HTTPServer,
    SimpleHTTPRequestHandler
)

from analyzer import analyze_resume


# Make sure the server runs from the project folder
os.chdir(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


class ResumeAnalyzerServer(
    SimpleHTTPRequestHandler
):


    def do_POST(self):

        if self.path != "/analyze":

            self.send_error(
                404,
                "Not Found"
            )

            return


        try:

            # Read incoming data
            content_length = int(
                self.headers.get(
                    "Content-Length",
                    0
                )
            )


            data = self.rfile.read(
                content_length
            )


            # Convert JSON to Python dictionary
            request_data = json.loads(
                data.decode("utf-8")
            )


            job_description = (
                request_data
                .get(
                    "job_description",
                    ""
                )
            )


            resumes = (
                request_data
                .get(
                    "resumes",
                    []
                )
            )


            results = []


            # Analyze every resume
            for resume_data in resumes:

                filename = (
                    resume_data
                    .get(
                        "filename",
                        "Unknown"
                    )
                )


                resume_text = (
                    resume_data
                    .get(
                        "text",
                        ""
                    )
                )


                print(
                    "Analyzing:",
                    filename
                )


                result = analyze_resume(
                    job_description,
                    resume_text
                )


                result["filename"] = filename


                results.append(result)


            # Sort candidates by score
            results.sort(
                key=lambda x:
                x["overall_score"],
                reverse=True
            )


            # Add ranking
            for index, result in enumerate(
                results,
                start=1
            ):

                result["rank"] = index


            response = json.dumps(
                {
                    "results": results
                }
            )


            self.send_response(200)


            self.send_header(
                "Content-Type",
                "application/json"
            )


            self.send_header(
                "Content-Length",
                str(
                    len(
                        response.encode(
                            "utf-8"
                        )
                    )
                )
            )


            self.end_headers()


            self.wfile.write(
                response.encode(
                    "utf-8"
                )
            )


            print(
                "Analysis completed!"
            )


        except Exception as error:

            print(
                "ERROR:",
                error
            )


            response = json.dumps(
                {
                    "error":
                    str(error)
                }
            )


            self.send_response(500)


            self.send_header(
                "Content-Type",
                "application/json"
            )


            self.end_headers()


            self.wfile.write(
                response.encode(
                    "utf-8"
                )
            )


# Start server

server = HTTPServer(
    (
        "localhost",
        8001
    ),
    ResumeAnalyzerServer
)


print(
    "==================================="
)

print(
    "INTELLIGENT RESUME ANALYZER"
)

print(
    "Server running at:"
)

print(
    "http://localhost:8001/web/"
)

print(
    "==================================="
)


server.serve_forever()