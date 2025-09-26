import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import Register from "./Register";
import Login from "./Login";

function Home() {
  return (
    <div className="flex flex-col items-center justify-center h-screen bg-gray-50">
      <img src="/logo.png" alt="Cleclat Logo" className="w-40 mb-6" />
      <h1 className="text-3xl font-bold mb-6">Bienvenue sur Cleclat</h1>
      <div className="space-x-4">
        <Link to="/register" className="bg-blue-500 text-white px-4 py-2 rounded">
          Inscription
        </Link>
        <Link to="/login" className="bg-green-500 text-white px-4 py-2 rounded">
          Connexion
        </Link>
      </div>
    </div>
  );
}

export default function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/register" element={<Register />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </Router>
  );
}
