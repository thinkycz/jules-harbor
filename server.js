const express = require('express');
const path = require('path');

const app = express();
const port = process.env.PORT || 3000;

app.use('/screens', express.static(path.join(__dirname, 'screens')));

app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'screens', 'Dashboard.html'));
});

app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
