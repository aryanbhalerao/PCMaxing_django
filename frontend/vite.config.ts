import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      // Proxy API calls to the local Django backend (manage.py runserver).
      '/_/backend': {
        target: 'http://localhost:8000',
        rewrite: (path) => path.replace(/^\/_\/backend/, ''),
      },
    },
  },
});
