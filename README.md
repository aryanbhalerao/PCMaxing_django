# PCMaxing.com
## PC Design web app with real time pricing and component compability checks.
Built with Django + Django REST Framework, React.js, TypeScript, and PostgreSQL.
Runs locally. Other tools used: Git, MS VS Code.

PCMaxing a web app to help you design your own custom computer. Select components easily using the active search boxes with quick suggesstions. Latest pricing and current tally is updated instantly using data served from the PostgreSQL database. Component Compatibility checks ensure that the selected components are compatible with each other. Smooth and interactive UI with dark mode further enhances the user experience. Print functionality allows to print the data in current instance as a invoice

## Running locally
- **Backend** (Django + PostgreSQL): see [backend/README.md](backend/README.md).
- **Frontend** (React + Vite): `cd frontend && npm install && npm run dev`, then open http://localhost:5173.

The backend serves the JSON API and can also serve the built React app
(`npm run build` in `frontend/`) directly at http://localhost:8000.

Screenshots:
![alt text](demo.png)
![alt text](demo_dark.png)

Invoice Printer Demo: [Sample Invoice](sampleInvoidPrint.pdf)