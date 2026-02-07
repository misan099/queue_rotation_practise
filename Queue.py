from collections import deque

def countStudentsprinters(students, jobs):

    queue = deque(students)

    job_index = 0
    rotations = 0

    while queue and rotations < len(queue):

        print("\nQueue:", list(queue))
        print("Top Job:", jobs[job_index])

        if queue[0] == jobs[job_index]:

            print("Student", queue[0], "got the job")

            queue.popleft()
            job_index += 1
            rotations = 0

        else:

            student = queue.popleft()
            queue.append(student)

            print("Student", student,
                  "Rotated to back")

            rotations += 1

    print("\nRemaining Students:", list(queue))

    return len(queue)


students = [1,0,1,0,0]
jobs     = [0,1,0,1,0]

print("Cannot get job:",
      countStudentsprinters(students, jobs))
