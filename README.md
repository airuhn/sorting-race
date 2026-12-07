# Sort Race Arena

**CISC-121 | Queen's University**

## 🎬 Demo Video

https://github.com/user-attachments/assets/1d785ff1-b8c7-4889-9d06-764aecc032c4

## Project Description

Sort Race Arena is a Python application using Tkinter that allows you to race sorting algorithms against each other and be able to visually see how they work through sorting. You are able to pick up to 3 algorithms, choose a starting pattern for the data and also predict who is the fastest. Each algorithm sorts its own copy of the same list, shown as bars visually so you can see why some algorithms are faster than others and how different batches of data can change the result. 

This program was targeted towards students learning about sorting and time complexity who find it easier to understand when looking at an algorithm work visually.

## Screenshots

*Figure 1: Main application interface.*

<img width="900" height="540" alt="visualization1" src="https://github.com/user-attachments/assets/1ed68cd9-5145-4e64-8c70-00544b043734" />

*Figure 2: Example of a finished race.*

<img width="900" height="540" alt="image" src="https://github.com/user-attachments/assets/20df6f08-8da4-4155-bb62-9858c669e841" />

## Features

- Select up to 3 sorting algorithms and see which one of them is the fastest at sorting! (Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, and Quick Sort)
- Change different starting patterns (Random, Nearly Sorted, Reversed, Few Unique)
- Change array size (10-120) and speed (1-10)
- Color coded bars: waiting, comparing, swapping/writing and sorted
- Predict the winner, allowing you to test your understanding in a visual way
- Live counter for amount of comparisons

## Technologies Used

- Python
- Tkinter

## Installation and Running the Application

### Prerequisites

- Python 3 with Tkinter (on a Mac with Homebrew Python, run `brew install python-tk`)

### Step 1: Clone the repository

`git clone https://github.com/airuhn/sorting-race`

### Step 2: Go into the project folder

`cd sorting-race`

### Step 3: Run the application

`python3 sort_race.py`

The project also has two files: `sorting.py` (consists of the five sorting algorithms and also the data patterns) and `sort_race.py` (the window and the race itself). Keep them within the same folder.

## Lessons Learned

While developing and creating this application, I learned how to connect Python to functions to a GUI and how to turn an algorithm into something that can be shown one step at a time visually. I've also noticed now that the starting data can be the deciding factor when it comes to the winner: Bubble Sort and Insertion Sort are both fast at sorting nearly sorted data, but slow on reversed data.

To test it, I ran every algorithm on every starting pattern and on lists with different sizes, and the app checks every finished race against `sorted()`.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Sort a random list with every algorithm | Sorted & verified | Successful | Pass |
| Sort a reversed list | Sorted & verified | Successful | Pass |
| Sort a nearly sorted list | Sorted & verified | Successful | Pass |
| Sort a list with many duplicates (Few unique) | Sorted & verified | Successful | Pass |
| Array size of 1 or 2 | No crash, sorted list | Successful | Pass |
| Pick a 4th algorithm | Warning message, box is unticked | Successful | Pass |
| Untick every algorithm | The last box stays ticked | Successful | Pass |
| Use Step, Pause, Resume and Reset during a race | Race continues or restarts correctly | Successful | Pass |

## Opportunities

In the future, I would like to extend this application by:

- Adding more algorithms that exist such as heap sort.
- Letting the user type in their own list of numbers/data.
- Letting the user choose the Quick Sort pivot (first, last or middle).
- Adding a graph that would compare the number of steps between the algorithms.

## Wins

I am particularly proud of getting the race itself to work, as I spent a lot of time debugging and going through the code to get it to work especially with every algorithm running side by side on the same data. Additionally, I enjoyed creating something that would help myself going forward as I learn and remember things better when it's shown in a visual manner. I was surprised on how much work it took to create a simple program like this to run without bugs and is one of my first projects that i've ever worked on by myself.

## Acknowledgements

- CISC-121 course notes on quadratic sorting and recursive sorting (Dr. Rahatara Ferdousi).
- Tkinter documentation: https://docs.python.org/3/library/tkinter.html
