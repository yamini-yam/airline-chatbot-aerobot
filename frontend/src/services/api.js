import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export const sendMessage = async (message) => {
    const response = await axios.post(`${API_BASE_URL}/chat`, { text: message });
    return response.data;
};

export const getAnalytics = async () => {
    const response = await axios.get(`${API_BASE_URL}/analytics`);
    return response.data;
};