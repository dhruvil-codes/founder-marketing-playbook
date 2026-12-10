import {StrictMode} from 'react';
import {createRoot} from 'react-dom/client';
import '@/components/lime/styles.css';
import {LimePortalProvider} from '@/lib/lime/portal';
import {ToastProvider} from '@/components/lime/ui/toast';
import App from './App';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <LimePortalProvider>
      <ToastProvider>
        <App />
      </ToastProvider>
    </LimePortalProvider>
  </StrictMode>,
);
