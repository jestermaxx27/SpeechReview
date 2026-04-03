import React from 'react';
import { Box, Paper, Typography } from '@mui/material';
import { Bar, Pie } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend);

export function EmotionBarChart({ emotions }) {
  if (!emotions || Object.keys(emotions).length === 0) return null;
  const data = {
    labels: Object.keys(emotions),
    datasets: [
      {
        label: 'Emotion Count',
        data: Object.values(emotions),
        backgroundColor: [
          '#FFD700', '#FFB347', '#FF6961', '#77DD77', '#AEC6CF', '#CBAACB', '#B39EB5', '#779ECB',
        ],
      },
    ],
  };
  return (
    <Paper sx={{ p: 2, mb: 2 }}>
      <Typography variant="subtitle1" color="primary" gutterBottom>
        Emotion Distribution (Bar)
      </Typography>
      <Bar data={data} options={{ responsive: true, plugins: { legend: { display: false } } }} />
    </Paper>
  );
}

export function EmotionPieChart({ emotions }) {
  if (!emotions || Object.keys(emotions).length === 0) return null;
  const data = {
    labels: Object.keys(emotions),
    datasets: [
      {
        label: 'Emotion Count',
        data: Object.values(emotions),
        backgroundColor: [
          '#FFD700', '#FFB347', '#FF6961', '#77DD77', '#AEC6CF', '#CBAACB', '#B39EB5', '#779ECB',
        ],
      },
    ],
  };
  return (
    <Paper sx={{ p: 2, mb: 2 }}>
      <Typography variant="subtitle1" color="primary" gutterBottom>
        Emotion Distribution (Pie)
      </Typography>
      <Pie data={data} options={{ responsive: true }} />
    </Paper>
  );
}
