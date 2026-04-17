# React Native Mobile App Guide

## Phase 2: Create React Native App

### Prerequisites:
- Node.js installed
- Expo CLI (easiest way to start)

### Step 1: Install Expo CLI
```bash
npm install -g expo-cli
```

### Step 2: Create New React Native Project
```bash
npx create-expo-app chatDEVE-mobile
cd chatDEVE-mobile
```

### Step 3: Install Dependencies
```bash
npm install axios react-native-gifted-chat
```

### Step 4: Create App.js

```javascript
import React, { useState, useCallback, useEffect } from 'react';
import { GiftedChat } from 'react-native-gifted-chat';
import { StyleSheet, View } from 'react-native';
import axios from 'axios';

const API_URL = 'YOUR_API_URL_HERE'; // Replace with your deployed API URL

export default function App() {
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    setMessages([
      {
        _id: 1,
        text: 'Hello! I am chatDEVE. How can I help you today?',
        createdAt: new Date(),
        user: {
          _id: 2,
          name: 'chatDEVE',
          avatar: '🤖',
        },
      },
    ]);
  }, []);

  const onSend = useCallback(async (newMessages = []) => {
    const userMessage = newMessages[0];
    
    // Add user message to chat
    setMessages(previousMessages =>
      GiftedChat.append(previousMessages, newMessages)
    );

    try {
      // Build history for API
      const history = messages.map(msg => ({
        role: msg.user._id === 1 ? 'user' : 'assistant',
        content: msg.text
      }));

      // Call API
      const response = await axios.post(`${API_URL}/chat`, {
        message: userMessage.text,
        history: history
      });

      // Add AI response to chat
      const aiMessage = {
        _id: Math.random().toString(),
        text: response.data.response,
        createdAt: new Date(),
        user: {
          _id: 2,
          name: 'chatDEVE',
          avatar: '🤖',
        },
      };

      setMessages(previousMessages =>
        GiftedChat.append(previousMessages, [aiMessage])
      );
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = {
        _id: Math.random().toString(),
        text: 'Sorry, I encountered an error. Please try again.',
        createdAt: new Date(),
        user: {
          _id: 2,
          name: 'chatDEVE',
          avatar: '🤖',
        },
      };
      setMessages(previousMessages =>
        GiftedChat.append(previousMessages, [errorMessage])
      );
    }
  }, [messages]);

  return (
    <View style={styles.container}>
      <GiftedChat
        messages={messages}
        onSend={messages => onSend(messages)}
        user={{
          _id: 1,
        }}
        placeholder="Type a message..."
        alwaysShowSend
        renderUsernameOnMessage
        messagesContainerStyle={styles.messagesContainer}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#000000',
  },
  messagesContainer: {
    backgroundColor: '#000000',
  },
});
```

### Step 5: Customize Theme (app.json)

```json
{
  "expo": {
    "name": "chatDEVE",
    "slug": "chatdeve",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#000000"
    },
    "primaryColor": "#FFD700",
    "backgroundColor": "#000000"
  }
}
```

### Step 6: Run the App

**On iOS Simulator:**
```bash
npm run ios
```

**On Android Emulator:**
```bash
npm run android
```

**On Your Phone (Easiest):**
```bash
npm start
```
Then scan the QR code with Expo Go app

### Step 7: Deploy API Backend

Deploy your `api.py` to:
- **Render** (free tier): https://render.com
- **Railway** (free tier): https://railway.app
- **Heroku** (paid): https://heroku.com

### Step 8: Build for Production

**Android APK:**
```bash
eas build --platform android
```

**iOS App:**
```bash
eas build --platform ios
```

### Step 9: Publish to Stores

- **Google Play Store**: $25 one-time fee
- **Apple App Store**: $99/year

---

## Summary:

### Option 1 (PWA):
✅ Files created and ready
✅ Just need to create icons
✅ Push to GitHub and it's live
✅ Users can install from browser

### Option 2 (React Native):
✅ API backend created (`api.py`)
✅ Guide provided above
⏳ Need to create React Native project
⏳ Need to deploy API
⏳ Need to build mobile app

**Next Steps:**
1. For PWA: Create icons and push to GitHub
2. For React Native: Follow the guide above
