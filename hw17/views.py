from django.shortcuts import render, redirect

# Temporary in-memory storage
students = []

def index(request):
    query = request.GET.get('search', '')
    if query:
        filtered_students = [
            s for s in students if query.lower() in s['name'].lower()
        ]
    else:
        filtered_students = students

    return render(request, 'students/index.html', {
        'students': filtered_students
    })


def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        student_class = request.POST['student_class']
        age = request.POST['age']

        students.append({
            'id': len(students),
            'name': name,
            'class': student_class,
            'age': age
        })
        return redirect('index')


def edit_student(request, id):
    student = students[id]

    if request.method == 'POST':
        student['name'] = request.POST['name']
        student['class'] = request.POST['student_class']
        student['age'] = request.POST['age']
        return redirect('index')

    return render(request, 'students/edit.html', {'student': student})


def delete_student(request, id):
    students.pop(id)
    return redirect('index')
