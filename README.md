## NSI

The purpose of this repository is to publish all the code written (for assignments and in-class work) as part of the "Digital and Computer Science" (*Numérique et Science de l'Informatique*) course.

I am taking this course as a student in the *première générale* year (the penultimate year of high school) at a *lycée* in France—which is why many of the character strings in the code are in French.

### The names of each program follow a specific structure:

`YYYY-MM-DD_<type>[g]_<subject>`

 - **`YYYY-MM-DD`**: the date the code was written (in class) or the due date (for an assignment)

 - **`<type>`**: the nature of the assignment, represented by two letters:
   - `dm` : assignment outside of class hours
   - `cl` : code written in class (lectures, lab sessions, exercises)
   - `ax` : supplementary files (tools, personal scripts, drafts)
 - **`g`** *(optional)* : added as a 3rd letter when the code was written in a group (`dmg`, `clg`)
 - **`<subject>`** : short description in lowercase and without accents, separated by hyphens

### Some functions will be reused multiple times, across several files:

When a file needs to reuse a previously written function, that function is moved to `common.py`, accompanied by a comment indicating the date it was first written. The function is then imported wherever it is needed, thereby adhering to the DRY (Don't Repeat Yourself) principle.