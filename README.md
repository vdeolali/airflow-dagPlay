Airflow Play

DAGs is python based, generate tasks using dynamic inputs. Execute a different set of tasks based on condition or result. 
To run do this:

1. Open three terminals and set AIRFLOW_HOME in each one of them
2. In one terminal start the webserver
     % airflow api-server --port 8080 (make sure it is 8080 because the other daemons expect this.)
3. In 2nd terminal start scheduler
     % airflow scheduler
4. In the 3rd terminal start dag-processor
     % airflow dag-processor

In your browser type the URL localhost:8080

The username is admin and password is in the airflow directory. 

<img width="1970" height="1361" alt="image" src="https://github.com/user-attachments/assets/cf095072-5f2e-4ab7-b938-837d3a1de821" />
