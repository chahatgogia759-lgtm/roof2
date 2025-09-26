# multiuser_blockchain_diary.py

import streamlit as st
import hashlib
import datetime

# ---------------- Blockchain Logic ----------------

class Block:
    def __init__(self, index, timestamp, data, previous_hash, user):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.user = user
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.user}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
    
    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), "Genesis Block", "0", "System")
    
    def get_last_block(self):
        return self.chain[-1]
    
    def add_block(self, data, user):
        last_block = self.get_last_block()
        new_block = Block(
            index=last_block.index + 1,
            timestamp=str(datetime.datetime.now()),
            data=data,
            previous_hash=last_block.hash,
            user=user
        )
        self.chain.append(new_block)
    
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True
    
    def get_chain_data(self, user=None):
        if user:
            return [
                {
                    "Index": block.index,
                    "Timestamp": block.timestamp,
                    "Entry": block.data,
                    "User": block.user,
                    "Hash": block.hash,
                    "Previous Hash": block.previous_hash
                }
                for block in self.chain if block.user == user
            ]
        else:
            return [
                {
                    "Index": block.index,
                    "Timestamp": block.timestamp,
                    "Entry": block.data,
                    "User": block.user,
                    "Hash": block.hash,
                    "Previous Hash": block.previous_hash
                }
                for block in self.chain
            ]

# ---------------- Streamlit App ----------------

st.set_page_config(page_title="Multi-User Blockchain Diary", page_icon="📔", layout="centered")
st.title("📔 Multi-User Blockchain Diary")

# Initialize blockchain in session state
if 'diary_chain' not in st.session_state:
    st.session_state['diary_chain'] = Blockchain()

# User login simulation (simple username input)
st.sidebar.subheader("Login / User")
username = st.sidebar.text_input("Enter your username:", "")

if username.strip() == "":
    st.warning("Please enter a username to access your diary.")
    st.stop()

st.sidebar.success(f"Logged in as: {username}")

# Add new entry
st.subheader(f"Add a Diary Entry ({username})")
entry = st.text_area("Write your diary entry here:")

if st.button("Add Entry"):
    if entry.strip() != "":
        st.session_state['diary_chain'].add_block(entry.strip(), username)
        st.success("✅ Diary entry added to the blockchain!")
    else:
        st.warning("Please write something before adding.")

# Display user's diary timeline
st.subheader(f"{username}'s Diary Timeline")
chain_data = st.session_state['diary_chain'].get_chain_data(user=username)
for block in reversed(chain_data):  # Latest first
    st.markdown(f"**Date:** {block['Timestamp']}")
    st.markdown(f"**Entry:** {block['Entry']}")
    st.markdown(f"**Hash:** {block['Hash']}")
    st.markdown("---")

# Blockchain integrity check
st.subheader("Blockchain Integrity Check")
if st.session_state['diary_chain'].is_chain_valid():
    st.success("✅ Blockchain is valid. All entries are intact.")
else:
    st.error("⚠️ Blockchain has been tampered with!")

# Optional: show all users' entries
if st.checkbox("Show all users' diary entries"):
    st.subheader("All Users' Diary Entries")
    all_data = st.session_state['diary_chain'].get_chain_data()
    for block in reversed(all_data):
        st.markdown(f"**User:** {block['User']}")
        st.markdown(f"**Date:** {block['Timestamp']}")
        st.markdown(f"**Entry:** {block['Entry']}")
        st.markdown(f"**Hash:** {block['Hash']}")
        st.markdown("---")
