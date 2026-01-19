<!DOCTYPE html>
<html>
<head>
    <title>Color CRUD</title>
    <style>
        body {
            font-family: sans-serif;
            transition: 0.5s;
        }
        .box {
            max-width: 500px;
            margin: 50px auto;
            padding: 20px;
            background: white;
            border-radius: 10px;
        }
        button {
            cursor: pointer;
        }
    </style>
</head>
<body>
<div class="box">
    <h2>📝 Task CRUD</h2>

    <form method="POST" action="/task">
        @csrf
        <input name="title" placeholder="New task">
        <button>Add</button>
    </form>

    <ul>
        @foreach($tasks as $task)
            <li>
                {{ $task->title }}

                <form method="POST" action="/task/{{ $task->id }}" style="display:inline">
                    @csrf
                    @method('DELETE')
                    <button>❌</button>
                </form>
            </li>
        @endforeach
    </ul>
</div>

<script>
    // 🎨 RANDOM COLOR FEATURE
    const colors = [
        "#FFDEE9", "#B5FFFC", "#C9FFBF",
        "#FEE140", "#FA709A", "#84FAB0"
    ];

    document.body.style.background =
        colors[Math.floor(Math.random() * colors.length)];
</script>

</body>
