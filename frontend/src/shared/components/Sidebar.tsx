import { NavLink } from "react-router-dom";

const links = [
  { to: "/dashboard", label: "Dashboard" },
  { to: "/documents", label: "My Documents" },
  { to: "/schemes", label: "Schemes" },
  { to: "/document-services", label: "Document Services" },
  { to: "/ai-assistant", label: "AI Assistant" },
];

export function Sidebar() {
  return (
    <aside className="w-60 border-r h-screen p-4">
      <nav className="flex flex-col gap-2">
        {links.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            className={({ isActive }) =>
              `px-3 py-2 rounded-md text-sm ${
                isActive ? "bg-slate-200 font-medium" : "hover:bg-slate-100"
              }`
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}