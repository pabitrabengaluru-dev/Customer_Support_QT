You’re very close—this is a **state schema mismatch** issue in **LangGraph**, not an LLM problem.

---

## ❌ Why this error happens

```python
KeyError: 'message'
```

Because you wrote:

```python
state["message"]   # ❌ wrong key
```

But **`MessagesState` uses the key `messages` (plural)**.

---

## ✅ Correct fix

Change this line:

```python
res = large_model.invoke(role + state["message"])
```

👉 to:

```python
res = large_model.invoke(role + state["messages"])
```

---

## 🧠 Important concept (this is where most people slip)

### `MessagesState` structure:

```python
{
    "messages": [BaseMessage, BaseMessage, ...]
}
```

NOT:

```python
{
    "message": ...
}
```

---

## ⚠️ Another bug in your return

You wrote:

```python
return {"messages": res}
```

But `res` is a **single message**, while state expects a **list**.

---

## ✅ Correct version of your function

```python
from langchain_core.messages import SystemMessage

def ask_llm(state: MessagesState):
    role = [SystemMessage(content="you are an expert in customer support")]
    
    res = large_model.invoke(role + state["messages"])
    
    return {
        "messages": state["messages"] + [res]   # ✅ append properly
    }
```

---

## 🚀 Even cleaner (recommended pattern)

```python
def ask_llm(state: MessagesState):
    messages = [
        SystemMessage(content="you are an expert in customer support"),
        *state["messages"]
    ]

    res = large_model.invoke(messages)

    return {"messages": state["messages"] + [res]}
```

---

## 🔥 Key takeaways

* ✅ Always use `"messages"` (plural)
* ✅ State stores a **list of messages**
* ✅ Always **append**, don’t overwrite
* ❌ Never return a single message directly

---

If you want, I can help you build a **complete LangGraph agent with memory + tools** from this point 👍

