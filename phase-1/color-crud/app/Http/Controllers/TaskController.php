<?php

namespace App\Http\Controllers;

use App\Models\Task;
use Illuminate\Http\Request;

class TaskController extends Controller
{
    public function index(){
        return view('tasks' , [
            'tasks' => Task::latest()->get()
        ]);
    }

    public function store(Request $request){
        $request->validate([
            'title' => 'required',
        ]);
        Task::create($request->only('title'));
        return redirect()->back();
    }

    public function update(Request $request , Task $task){
        $task->update($request->only('title'));
        return redirect()->back();
    }

    public function destroy(Task $task){
        $task->delete();
        return redirect()->back();
    }

}
