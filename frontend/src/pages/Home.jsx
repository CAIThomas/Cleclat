import { Link } from "react-router-dom";
import logo from "../assets/cleclat-logo.png";
import "./Home.css";

export default function Home() {
  return (
    <div className="home-container">
      {/* Logo */}
      <header className="home-header">
        <img src={logo} alt="Cleclat Logo" className="home-logo" />
      </header>

      {/* Boutons */}
      <main className="home-buttons">
        <Link to="/login" className="btn btn-login">
          Connexion
        </Link>
        <Link to="/register" className="btn btn-register">
          Inscription
        </Link>
      </main>
    </div>
  );
}
