-----------------------Project-----------------------------------
Run Project: 
python3 app.py

open Browser: 
http://localhost:5000


Test API (VERY IMPORTANT)

Add students in List: 

curl -X POST http://localhost:5000/add \
-H "Content-Type: application/json" \
-d '{"name":"Aditya","age":22}'


Check Students is added or not:

curl http://localhost:5000/students

------------------------------------------------------------

---------------------------Github---------------------------

git init
