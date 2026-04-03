
import React, { useState } from 'react';
import { Container, Typography, Box, Button, LinearProgress, Paper, Grid, List, ListItem, ListItemText, Alert } from '@mui/material';
import { EmotionBarChart, EmotionPieChart } from './EmotionCharts';
import { styled } from '@mui/material/styles';
import axios from 'axios';

const Input = styled('input')({
  display: 'none',
});

function App() {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setResult(null);
    setError('');
  };

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setResult(null);
    setError('');
    const formData = new FormData();
    formData.append('file', file);
    try {
      const response = await axios.post('http://localhost:8000/analyze', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
        timeout: 10 * 60 * 1000, // 10 min
      });
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.error || 'Upload or analysis failed.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <Container maxWidth="md" sx={{ py: 5 }}>
      <Paper elevation={4} sx={{ p: 4, borderRadius: 3 }}>
        <Typography variant="h4" align="center" gutterBottom color="primary">
          Speech Analyzer Dashboard
        </Typography>
        <Typography align="center" color="text.secondary" sx={{ mb: 3 }}>
          Upload a video of your presentation to receive business-grade feedback on emotion, tone, pacing, and gestures.
        </Typography>
        <Box textAlign="center" sx={{ mb: 2 }}>
          <label htmlFor="upload-video">
            <Input
              accept="video/*"
              id="upload-video"
              type="file"
              onChange={handleFileChange}
              disabled={uploading}
            />
            <Button variant="contained" component="span" disabled={uploading}>
              Choose Video
            </Button>
          </label>
          {file && (
            <Typography variant="body2" sx={{ mt: 1 }}>
              Selected: {file.name}
            </Typography>
          )}
        </Box>
        <Box textAlign="center" sx={{ mb: 2 }}>
          <Button
            variant="contained"
            color="primary"
            onClick={handleUpload}
            disabled={!file || uploading}
            size="large"
          >
            Analyze
          </Button>
        </Box>
        {uploading && <LinearProgress sx={{ mb: 2 }} />}
        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
        {result && (
          <Box sx={{ mt: 4 }}>
            <Typography variant="h5" gutterBottom color="primary">
              Analysis Results
            </Typography>
            {/* Emotion Charts */}
            <Grid container spacing={2}>
              <Grid item xs={12} md={6}>
                <EmotionBarChart emotions={result.emotions} />
              </Grid>
              <Grid item xs={12} md={6}>
                <EmotionPieChart emotions={result.emotions} />
              </Grid>
            </Grid>
            {/* Key Metrics */}
            <Grid container spacing={2} sx={{ mb: 2 }}>
              <Grid item xs={12} sm={6} md={4}>
                <Paper sx={{ p: 2, textAlign: 'center', bgcolor: '#fffbe6' }}>
                  <Typography variant="subtitle1">Dominant Emotion</Typography>
                  <Typography variant="h6">{result.dominant_emotion}</Typography>
                </Paper>
              </Grid>
              <Grid item xs={12} sm={6} md={4}>
                <Paper sx={{ p: 2, textAlign: 'center', bgcolor: '#e6fff7' }}>
                  <Typography variant="subtitle1">Gestures Detected</Typography>
                  <Typography variant="h6">{result.gestures_detected}</Typography>
                </Paper>
              </Grid>
              <Grid item xs={12} sm={6} md={4}>
                <Paper sx={{ p: 2, textAlign: 'center', bgcolor: '#e6f0ff' }}>
                  <Typography variant="subtitle1">Tempo (BPM)</Typography>
                  <Typography variant="h6">{result.tempo_bpm}</Typography>
                </Paper>
              </Grid>
            </Grid>
            <Grid container spacing={2} sx={{ mb: 2 }}>
              <Grid item xs={12} sm={6}>
                <Paper sx={{ p: 2, bgcolor: '#f3e6ff' }}>
                  <Typography variant="subtitle2">Speech Duration</Typography>
                  <Typography>{result.duration_sec} seconds</Typography>
                </Paper>
              </Grid>
              <Grid item xs={12} sm={6}>
                <Paper sx={{ p: 2, bgcolor: '#ffe6f0' }}>
                  <Typography variant="subtitle2">Voice Energy (RMS)</Typography>
                  <Typography>{result.voice_rms}</Typography>
                </Paper>
              </Grid>
            </Grid>
            {/* Analysis and Suggestions */}
            <Grid container spacing={2}>
              <Grid item xs={12} sm={6}>
                <Paper sx={{ p: 2, bgcolor: '#e6f7ff' }}>
                  <Typography variant="subtitle1" color="primary">Analysis</Typography>
                  <List dense>
                    {result.analysis.map((a, i) => (
                      <ListItem key={i}>
                        <ListItemText primary={a} />
                      </ListItem>
                    ))}
                  </List>
                </Paper>
              </Grid>
              <Grid item xs={12} sm={6}>
                <Paper sx={{ p: 2, bgcolor: '#fff0e6' }}>
                  <Typography variant="subtitle1" color="primary">Suggestions</Typography>
                  <List dense>
                    {result.suggestions.map((s, i) => (
                      <ListItem key={i}>
                        <ListItemText primary={s} />
                      </ListItem>
                    ))}
                  </List>
                </Paper>
              </Grid>
            </Grid>
          </Box>
        )}
      </Paper>
    </Container>
  );
}

export default App;
