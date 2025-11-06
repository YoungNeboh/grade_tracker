# Concepts: Nested dictionaries, loops, functions
# Build a dictionary of students and subjects with grades.
#     * Add students and grades
#     * Compute average and top scorer
#     * Display all results in a formatted table
# Bonus: Sort students by average grade descending.

grade_reports = {
    "Walter White": {"Physics": 82, "Chemistry": 99, "Philosophy": 72, "Biology": 77, "Mathematics": 89},
    "Lelouch vi Brittania": {"Physics": 90, "Chemistry": 92, "Philosophy": 100, "Biology": 88, "Mathematics": 93},
    "Tony Stark": {"Physics": 100, "Chemistry": 90, "Philosophy": 90, "Biology": 92, "Mathematics": 100},
    "Tyrion Lannister": {"Physics": 77, "Chemistry": 80, "Philosophy": 93, "Biology": 83, "Mathematics": 80},
    "Gregory House": {"Physics": 83, "Chemistry": 89, "Philosohpy": 78, "Biology": 97, "Mathematics": 80},
    "Sherlock Holmes": {"Physics": 90, "Chemistry": 90, "Philosophy": 100, "Biology": 87, "Mathematics": 85}
}


def score_average(dictionary, subject):
    all_scores = []
    for student_scores in dictionary.values():
        all_scores.append(student_scores[subject.title()])  # put all scores associated with the chosen subject into all_scores
    avg = (sum(all_scores)) / len(all_scores)
    print(f"The average of scores in {subject.title()} is {avg}")



def top_scorer(dictionary, subject):
    # put all the students snd scores for the specified subject into one dictionary
    all_scorers = {student: subjects[subject.title()] for student, subjects in dictionary.items() if subject.title() in subjects}
    max_score = max(all_scorers.values())
    # pick out every student whose score matches the top score
    top_scorers = {student: score for student, score in all_scorers.items() if score == max_score}

    print(f"The top scorer(s) in {subject.title()} is/are:")
    for index, key in enumerate(top_scorers, start=1):
        print(f"{index}. {key}: {top_scorers[key]}")



score_average(grade_reports, 'mathematics')
top_scorer(grade_reports, 'philosophy')

