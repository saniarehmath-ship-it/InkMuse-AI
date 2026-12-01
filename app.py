import streamlit as st
import json
import os

SETTINGS_FILE = "settings.json"

DEFAULT_SETTINGS = {
    "author": "Writer",
    "theme": "Warm Ivory",
    "font": "Georgia",
    "autosave": True,
    "word_count": True
}

def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as file:
            return {**DEFAULT_SETTINGS, **json.load(file)}
    return DEFAULT_SETTINGS.copy()

def save_settings(settings):
    with open(SETTINGS_FILE, "w") as file:
        json.dump(settings, file, indent=4)

if "settings" not in st.session_state:
    st.session_state.settings = load_settings()

st.set_page_config(
    page_title="The Story Atelier",
    page_icon="📖",
    layout="wide"
)

FILE = "books.json"

def load_books():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        for title, content in data.items():
            if isinstance(content, str):
                data[title] = {"Chapter 1": content}

        return data
    return {}

def save_books():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(st.session_state.books, f, indent=4)

if "books" not in st.session_state:
    st.session_state.books = load_books()
    theme = st.session_state.settings["theme"]

theme = st.session_state.settings.get("theme","Warm Ivory")

themes = {
    "Warm Ivory": {
        "bg": "#F7EEE5", "text": "#30212B",
        "panel": "#FFFFFF", "accent": "#783F55"
    },
    "Dark Mode": {
        "bg": "#211B24", "text": "#F8EDF3",
        "panel": "#342B38", "accent": "#C17B9B"
    },
    "Soft Rose": {
        "bg": "#FBE9EF", "text": "#432B36",
        "panel": "#FFF8FA", "accent": "#A64D70"
    }
}

colors = themes[theme]

st.markdown("""
<style>
.stApp {
    background: #F7EEE5;
    color: #30212B;
}

[data-testid="stSidebar"] {
    background: #392333;
}

[data-testid="stSidebar"] * {
    color: #FFF5EF !important;
}

h1, h2, h3, p, label, span {
    color: #30212B;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] p {
    color: #FFF5EF !important;
}

.hero {
    background: linear-gradient(120deg, #54283E, #805064);
    padding: 48px 40px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-family: Georgia, serif;
    font-size: 42px;
}

.hero p {
    color: #FCE9E7 !important;
    font-size: 17px;
}

.stat {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E7D5D0;
}

.stat h2 {
    color: #783F55 !important;
    font-size: 30px;
}

.stat p {
    color: #62505A !important;
}

.panel {
    background: #FFFFFF;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #E7D5D0;
    margin: 10px 0;
}

.stButton button {
    background: #783F55;
    color: white !important;
    border-radius: 10px;
    border: none;
}

.stButton button:hover {
    background: #54283E;
    color: white !important;
}

input, textarea {
    background-color: #FFFFFF !important;
    color: #30212B !important;
}

[data-testid="stSelectbox"] label,
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label {
    color: #30212B !important;
}
/* Text visibility fix */
p, label, span, h1, h2, h3, h4 {
    color: #34232D !important;
}

/* Buttons */
.stButton button {
    color: #FFFFFF !important;
    background-color: #71334F !important;
    border: none !important;
}

/* Success and information messages */
.stAlert, .stAlert p {
    color: #FFFFFF !important;
}

/* Writing area */
textarea {
    color: #34232D !important;
    background-color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)


st.sidebar.markdown(
    "<h1>✦ The Story Atelier</h1>"
    "<p>Your personal writing sanctuary</p>",
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "EXPLORE",
    ["Home", "My Books", "Writing Room",
     "AI Assistant", "Settings"]
)

books = st.session_state.books

total_chapters = sum(len(chapters) for chapters in books.values())

total_words = sum(
    len(text.split())
    for chapters in books.values()
    for text in chapters.values()
)


# HOME PAGE

if page == "Home":

    st.markdown("""
    <div class="hero">
        <p>✦ YOUR CREATIVE SANCTUARY</p>
        <h1>Every story deserves<br>a beautiful beginning.</h1>
        <p>A quiet space for your imagination to become a book.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
<style>
.stApp {{
    background-color: {colors["bg"]} !important;
    color: {colors["text"]} !important;
}}

h1, h2, h3, p, label, span {{
    color: {colors["text"]} !important;
}}

.stat, .panel {{
    background-color: {colors["panel"]} !important;
    border-color: {colors["accent"]} !important;
}}

.stButton button {{
    background-color: {colors["accent"]} !important;
    color: white !important;
}}

textarea, input {{
    background-color: {colors["panel"]} !important;
    color: {colors["text"]} !important;
}}
</style>
""", unsafe_allow_html=True)

    st.subheader("Your Writing Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f'<div class="stat"><p>📚 TOTAL BOOKS</p>'
            f'<h2>{len(books)}</h2></div>',
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f'<div class="stat"><p>✍️ CHAPTERS</p>'
            f'<h2>{total_chapters}</h2></div>',
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            f'<div class="stat"><p>📝 WORDS WRITTEN</p>'
            f'<h2>{total_words:,}</h2></div>',
            unsafe_allow_html=True
        )

    st.write("")

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="panel">
        <h3>✍️ Your next chapter awaits</h3>
        <p>Pick up where your imagination left off.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Continue Writing →"):
            st.session_state.go_to_writing = True
            st.rerun()

    with right:
        st.markdown("""
        <div class="panel">
        <h3>📖 A new story begins</h3>
        <p>Create a new world, one page at a time.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Create a New Book →"):
            st.session_state.go_to_books = True
            st.rerun()

    if st.session_state.get("go_to_writing"):
        st.session_state.go_to_writing = False
        st.info("Choose Writing Room from the sidebar.")

    if st.session_state.get("go_to_books"):
        st.session_state.go_to_books = False
        st.info("Choose My Books from the sidebar.")

    st.subheader("Your Library")

    if books:
        for title in books:
            st.markdown(
                f'<div class="panel">📕 <b>{title}</b></div>',
                unsafe_allow_html=True
            )
    else:
        st.info("Your library is waiting for its first story.")

    st.markdown("""
    <div class="panel">
    <h3>🌷 A little inspiration</h3>
    <p>“Somewhere between imagination and ink,
    a whole new world is waiting to be discovered.”</p>
    </div>
    """, unsafe_allow_html=True)


# MY BOOKS

elif page == "My Books":

    st.title("📚 My Books")
    st.write("Your stories, all in one place.")

    new_book = st.text_input("Give your new book a title")

    if st.button("＋ Create My Book"):
        title = new_book.strip()

        if title and title not in books:
            books[title] = {}
            save_books()
            st.success("Your book has been created!")
            st.rerun()

        elif title in books:
            st.warning("This book already exists.")

    st.subheader("Your Library")

    if books:
        for title, chapters in books.items():
            st.markdown(
                f'<div class="panel"><h3>📖 {title}</h3>'
                f'<p>{len(chapters)} chapters</p></div>',
                unsafe_allow_html=True
            )
    else:
        st.info("Create your first book!")


# WRITING ROOM

elif page == "Writing Room":

    st.title("✍️ Writing Room")

    settings = st.session_state.settings
    font = settings.get("font", "Georgia")

    if books:
        book = st.selectbox("Choose your book", list(books.keys()))
        chapters = books[book]

        new_chapter = st.text_input("New chapter name")

        if st.button("＋ Add Chapter"):
            if new_chapter.strip() and new_chapter not in chapters:
                chapters[new_chapter] = ""
                save_books()
                st.rerun()

        if chapters:
            chapter = st.selectbox("Select chapter", list(chapters.keys()))
            editor_key = f"editor_{book}_{chapter}"

            if editor_key not in st.session_state:
                st.session_state[editor_key] = chapters[chapter]
            def autosave_story():
                if st.session_state.settings.get("autosave", True):
                    st.session_state.books[book][chapter] = st.session_state[editor_key]
                    save_books()

            story = st.text_area(
                "Let your imagination flow...",
                height=400,
                key=editor_key,
                on_change=autosave_story
            )

            st.markdown(
                f'<style>textarea {{font-family: "{font}" !important;}}</style>',
                unsafe_allow_html=True
            )

            if settings.get("word_count", True):
                st.write("Words:", len(story.split()))

            if st.button("Save Chapter"):
                chapters[chapter] = story
                save_books()
                st.success("Chapter saved!")

            if st.button("Delete Chapter"):
                del chapters[chapter]
                save_books()
                st.rerun()

        else:
            st.info("Create your first chapter.")

    else:
        st.info("Create a book in My Books first.")
# AI ASSISTANT

elif page == "AI Assistant":

    st.title("✦ AI Writing Companion")
    st.write("Your creative partner for every chapter.")

    st.markdown("### What would you like help with?")

    tool = st.selectbox(
        "Choose a writing tool",
        [
            "Rewrite my paragraph",
            "Improve grammar",
            "Continue my story",
            "Suggest plot twists",
            "Improve dialogue",
            "Describe a scene"
        ]
    )

    text = st.text_area(
        "Enter your text or story idea",
        height=250,
        placeholder="Write your thoughts here..."
    )

    style = st.selectbox(
        "Writing style",
        ["Natural", "Emotional", "Descriptive", "Simple", "Dramatic"]
    )

    if st.button("Generate suggestions ✨"):
        if text.strip():
            st.info(
                "Your request is ready. "
                "AI integration will be connected in the next stage."
            )
        else:
            st.warning("Please enter some text first.")
# SETTINGS
elif page == "Settings":

    st.title("⚙️ Settings")
    st.write("Personalise your writing sanctuary.")

    settings = st.session_state.settings

    st.subheader("👤 Author Profile")

    author = st.text_input(
        "Author name",
        value=settings["author"]
    )

    st.divider()

    st.subheader("🎨 Appearance")

    theme = st.selectbox(
        "Choose your theme",
        ["Warm Ivory", "Dark Mode", "Soft Rose"],
        index=["Warm Ivory", "Dark Mode", "Soft Rose"].index(settings["theme"])
    )

    font = st.selectbox(
        "Writing font",
        ["Georgia", "Arial", "Times New Roman"],
        index=["Georgia", "Arial", "Times New Roman"].index(settings["font"])
    )

    st.divider()

    st.subheader("✍️ Writing Preferences")

    autosave = st.checkbox(
        "Enable autosave",
        value=settings["autosave"]
    )

    word_count = st.checkbox(
        "Show word count",
        value=settings["word_count"]
    )

    st.divider()

    if st.button("Save Settings"):

        new_settings = {
            "author": author,
            "theme": theme,
            "font": font,
            "autosave": autosave,
            "word_count": word_count
        }

        save_settings(new_settings)

        st.session_state.settings = new_settings

        st.success("Your settings have been saved permanently! ✨")