import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:5000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getTodos = async () => {
  const response = await apiClient.get('/todos');
  return response.data;
};

export const createTodo = async (todoData) => {
  const response = await apiClient.post('/todos', todoData);
  return response.data;
};

export const updateTodo = async (id, updates) => {
  const response = await apiClient.put(`/todos/${id}`, updates);
  return response.data;
};

export const deleteTodo = async (id) => {
  await apiClient.delete(`/todos/${id}`);
};