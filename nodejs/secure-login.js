const express = require('express');
const bcrypt = require('bcrypt');
const app = express();
app.use(express.json());

// --- THE NODE.JS FIX ---
// Using bcrypt with a salt factor of 10.
const saltRounds = 10;

app.post('/register', async (req, res) => {
    const { username, password } = req.body;

    // THE 1-LINE FIX:
    const hashedPassword = await bcrypt.hash(password, saltRounds); // ✅ Secure & Salted
    
    // await db.users.insert({ username, password: hashedPassword });
    res.json({
        message: "User registered securely!",
        hash: hashedPassword
    });
});

app.post('/login', async (req, res) => {
    const { username, password } = req.body;
    
    // const user = await db.users.findOne({ username });
    // const match = await bcrypt.compare(password, user.password); // ✅ Prevent Timing Attacks
    
    res.json({ message: "Login verification logic set up!" });
});

app.listen(3000, () => console.log('OneLineCyberFix Node Server Running on port 3000'));
