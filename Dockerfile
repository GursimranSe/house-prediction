#use a lightweight Python image
FROM python:3.11-slim

#Set working directory
WORKDIR /code

#copy requirement and install
COPY ./requirement.txt /code/requirement.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirement.txt

#copy the app and saved model
COPY ./app /code/app
COPY ./model /code/model

# Expose port 80
EXPOSE 80

#Command to run the API
CMD ['uvicorn','app.main:app','--host','0.0.0.0','--port','80']