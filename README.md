To-Do List (Python)

A simple command-line to-do list built for DecodeLabs Industrial Training, Project 1.

## Features

- **Add tasks**: each task gets an automatic ID
- **View tasks**: shows `[ ]` pending and `[x]` completed, with a progress count
- **Mark done / undone**: toggle a task by its number
- **Delete tasks**: remove a task by its number
- **Search**: find tasks by keyword (not case-sensitive)
- **Saves automatically**: tasks are stored in `tasks.json` after every change
- **Input checks**: empty tasks, invalid numbers and unknown IDs are handled without crashing

 ## What I Learned

- **Lists**: I used `append()` to add tasks and a `for` loop to display them. Appending to the end of a list is fast (O(1)).
- **Dictionaries**: each task is a dictionary (`id`, `title`, `done`), like one row in a database table. The `id` works like a primary key.
- **File storage**: I saved the list to a JSON file so data isn't lost when the program closes, moving it from memory (RAM) to permanent storage.
- **IPO model**: I organised the code into Input, Process and Output sections.
- **Error handling**: I learned to check user input so wrong entries don't crash the program.
