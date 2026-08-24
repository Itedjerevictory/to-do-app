import { useState, useEffect } from 'react';
import TodoForm from './components/TodoForm';
import TodoList from './components/TodoList';
import { getTodos, createTodo, updateTodo, deleteTodo } from './services/api';
import './App.css';

function App() {
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadTodos() {
      try {
        const data = await getTodos();
        setTodos(data);
      } catch (err) {
        setError('Failed to load todos. Is the backend running?');
        console.error(err);
      } finally {
        setLoading(false);
      }
    }

    loadTodos();
  }, []);

  const handleAdd = async (todoData) => {
    try {
      const newTodo = await createTodo(todoData);
      setTodos((prevTodos) => [...prevTodos, newTodo]);
    } catch (err) {
      setError('Failed to add todo.');
      console.error(err);
    }
  };

  const handleToggle = async (id) => {
    const todo = todos.find((t) => t.id === id);
    if (!todo) return;

    try {
      const updatedTodo = await updateTodo(id, {
        completed: !todo.completed,
      });
      setTodos((prevTodos) =>
        prevTodos.map((t) => (t.id === id ? updatedTodo : t))
      );
    } catch (err) {
      setError('Failed to update todo.');
      console.error(err);
    }
  };

  const handleDelete = async (id) => {
    try {
      await deleteTodo(id);
      setTodos((prevTodos) => prevTodos.filter((t) => t.id !== id));
    } catch (err) {
      setError('Failed to delete todo.');
      console.error(err);
    }
  };

  return (
    <div className="app">
      <h1>My To-Do List</h1>

      <TodoForm onAdd={handleAdd} />

      {error && <p className="error-banner">{error}</p>}

      {loading ? (
        <p className="loading-state">Loading todos...</p>
      ) : (
        <TodoList
          todos={todos}
          onToggle={handleToggle}
          onDelete={handleDelete}
        />
      )}
    </div>
  );
}

export default App;