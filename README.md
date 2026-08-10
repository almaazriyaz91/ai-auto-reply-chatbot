# WhatsApp Auto-Reply AI Chatbot

An intelligent desktop automation tool that watches a chosen WhatsApp Desktop chat and automatically replies to incoming messages using Google's Gemini AI — responding in a natural, persona-driven conversational style rather than generic bot-like text.

> ⚙️ Source code for this project is kept private. This README documents the concept, features, and behavior of the project for showcase purposes.

---

## 🧠 What It Does

This project turns WhatsApp Desktop into a smart auto-responder. Once pointed at a specific contact, it continuously monitors that conversation and, whenever the contact sends a new message, generates a context-aware reply using AI — then sends it automatically, just like a real person typing back.

Instead of canned or templated responses, the AI reads the recent conversation history and crafts a reply that fits the tone and flow of the chat, written in the voice of a defined persona (bilingual, casual, human-like).

---

## ✨ Features

- **🔍 Automatic Contact Targeting** — Searches for and opens a specific contact's chat by name.
- **📖 Context-Aware Replies** — Reads recent chat history before generating a response, so replies stay relevant to the conversation rather than being generic.
- **🤖 AI-Powered Generation** — Uses Google's Gemini model to write natural, human-sounding responses.
- **🗣️ Persona-Based Tone** — Responses are generated in a consistent personal voice/style, including a natural mix of Hindi and English (Hinglish), matching how the persona would actually chat.
- **🔁 Continuous Monitoring** — Runs in a loop, watching for new incoming messages and responding automatically without manual intervention.
- **🔐 Environment-Based Configuration** — API credentials are kept out of source control using environment variables.

---

## 🛠️ Tech Stack

- **Python** — core automation logic
- **Google Gemini API** — AI-generated conversational responses
- **Desktop UI Automation** — for interacting with WhatsApp Desktop (reading and sending messages)
- **Clipboard Automation** — for reliable text transfer, including non-ASCII characters (Hindi/English)

---

## ⚠️ Disclaimer

This project interacts with WhatsApp Desktop through UI automation rather than an official API. It's built for personal experimentation and learning purposes. Automating messaging platforms may be against their terms of service, so use responsibly and at your own discretion — avoid using it for spam, mass messaging, or in ways that could disrupt or deceive others.

---

## 👤 About This Project

Built as a hands-on exploration of combining desktop automation with generative AI to create a practical, real-world personal assistant tool.

---

## 📬 Contact

- **Name:** Almaaz Riyaz
- **GitHub:** https://github.com/almaazriyaz91
- **LinkedIn:** https://www.linkedin.com/in/almaaz-riyaz-i1113/
- **Email:** almaazriyaz5@gmail.com
- **Portfolio:** https://almaaz-portfolio.netlify.app/

---

## 📄 License

This project is shared for showcase purposes.     *All rights reserved*.