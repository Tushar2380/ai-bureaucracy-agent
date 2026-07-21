import { createBrowserRouter } from "react-router-dom";
import { DashboardLayout } from "./layout/DashboardLayout";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <DashboardLayout />,
    children: [
      { path: "dashboard", element: <div>Dashboard Home</div> },
      { path: "documents", element: <div>Citizen Vault - Dev 1</div> },
      { path: "schemes", element: <div>Scheme Intelligence - Dev 1</div> },
      { path: "document-services", element: <div>Document Services - Dev 2</div> },
      { path: "ai-assistant", element: <div>AI Case Worker - Dev 3</div> },
    ],
  },
]);