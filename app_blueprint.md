# Mobile App Build Instructions for Cline

Build a React Native (Expo) app inside this `mobile-app` folder with 4 bottom navigation tabs:
1. **Dictionary Tab:** Search bar + category filter chips (All, Vegetables, Fruits, Spices, Herbs) connected to `GET /dictionary`. Show cards with medicinal qualities, uses, and safety precautions.
2. **Find Care Tab:** Matrimony-style filter bar (Specialty, Max Fee, Home Delivery Available toggle) connected to `GET /doctors`. Each doctor/clinic card has a "Connect & Chat" button.
3. **Clinic Chat & Order Tab:** WhatsApp-style chat interface with the selected clinic. Include an attachment button to pick/upload a medicine photo or prescription, enter delivery address, and submit to `POST /order-medicine`. Show simulated clinic bill reply and delivery status.
4. **Profile & Orders Tab:** Patient profile, saved delivery address, order tracking timeline, and mandatory medical disclaimer.
