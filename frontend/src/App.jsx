import { useState, useEffect } from 'react';
import './App.css';

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:4010';

function App() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/items`)
      .then(response => {
        if (!response.ok) {
          throw new Error('Error al cargar los datos');
        }
        return response.json();
      })
      .then(data => {
        setItems(data);
        setLoading(false);
      })
      .catch(err => {
        setError(err.message);
        setLoading(false);
      });
  }, []);

  const formatPrecio = (value) => {
    if (value == null) return '';
    return `$${value.toLocaleString('es-MX', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;  
  };

  const formatDiscount = (value) => {
    if (value == null) return '';
    const pct = value > 1 ? value : value * 100;
    return `${pct.toFixed(0)}%`;
  };

  if (loading) {
    return (
      <div className="container">
        <h1>Catálogo de Productos</h1>
        <p>Cargando productos...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container">
        <h1>Catálogo de Productos</h1>
        <p className="error">Error: {error}</p>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="header">
        <h1>🛒 Catálogo de Productos</h1>
      </div>

      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Precio</th>
              <th>Categoría</th>
              <th>Stock</th>
              <th>Descuento</th>
              <th>Descripción</th>
            </tr>
          </thead>
          <tbody>
            {items.length === 0 ? (
              <tr>
                <td colSpan="6" className="no-data">
                  Sin productos disponibles
                </td>
              </tr>
            ) : (
              items.map((item, index) => (
                <tr key={item.id || index}>
                  <td><strong>{item.nombre || ''}</strong></td>
                  <td className="num">{formatPrecio(item.precio)}</td>
                  <td>{item.categoria || ''}</td>
                  <td className="num">{item.stock || 0}</td>
                  <td className="num">{formatDiscount(item.descuento)}</td>
                  <td className="descripcion">{item.descripcion || ''}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default App;
