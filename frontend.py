from html import escape

class Frontend:
    def render(self, items: list[dict]) -> str:
        column_keys = ["nombre", "precio", "categoria", "stock", "descuento", "descripcion"]
        header_map = {
            "nombre": "Nombre",
            "precio": "Precio",
            "categoria": "Categoría",
            "stock": "Stock",
            "descuento": "Descuento",
            "descripcion": "Descripción",
        }

        def fmt(key: str, value):
            if value is None:
                return ""
            if key == "precio" and isinstance(value, (int, float)):
                return f"${value:,.2f}"
            if key == "descuento" and isinstance(value, (int, float)):
                pct = value if value > 1 else value * 100
                return f"{pct:.0f}%"
            if key == "stock" and isinstance(value, (int, float)):
                return f"{int(value)}"
            if key == "descripcion" and isinstance(value, str):
                return escape(value)[:100] + ("..." if len(value) > 100 else "")
            return escape(str(value))

        thead = "".join(f"<th>{header_map[k]}</th>" for k in column_keys)
        rows = "".join(
            "<tr>"
            + "".join(
                f"<td{' class=\"num\"' if k in ('precio','stock','descuento') else ''}>{fmt(k, item.get(k))}</td>"
                for k in column_keys
            )
            + "</tr>"
            for item in items
        )
        if not rows:
            rows = f"<tr><td colspan='{len(column_keys)}'>Sin datos</td></tr>"

        return f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Productos - MongoDB</title>
    <style>
      body {{ font-family: Arial, sans-serif; margin: 2rem; }}
      h1 {{ color: #333; }}
      table {{ border-collapse: collapse; width: 100%; margin-top: 1rem; }}
      th, td {{ border: 1px solid #ddd; padding: .75rem; text-align: left; }}
      th {{ background: #4CAF50; color: white; font-weight: bold; }}
      tr:nth-child(even) {{ background: #f9f9f9; }}
      tr:hover {{ background: #f0f0f0; }}
      td.num {{ text-align: right; font-weight: 500; }}
    </style>
  </head>
  <body>
    <h1>Catálogo de Productos</h1>
    <table>
      <thead><tr>{thead}</tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </body>
</html>"""
