from fastapi import FastAPI

app = FastAPI()

book_data = [
    {
        "title": "Think and Grow Rich",
        "author": "Napoleon Hill",
        "year": 1937
    }, 
    {
        "title": "The 7 Habits of Highly Effective People",
        "author": "Stephen R. Covey",
        "year": 1989
    },
    {
        "title": "How to Win Friends and Influence People",
        "author": "Dale Carnegie",
        "year": 1936
    }
]

studenr_test_scores = [
    {
        "name": "Alice",
        "score": 95
    },
    {
        "name": "Bob",
        "score": 89
    },
    {
        "name": "Charlie",
        "score": 92
    },
    {
        "name": "David",
        "score": 85
    },
    {
        "name": "Eve",
        "score": 88
    },
    {
        "name": "Frank",
        "score": 90
    }
]

@app.get("/books")
def get_books():
    return book_data

@app.get("/student_scores")
def get_student_scores():
    return studenr_test_scores