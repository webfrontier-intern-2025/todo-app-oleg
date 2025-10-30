const list = document.getElementById("list");
const form = document.getElementById("form");
const input = document.getElementById("input");

window.onload = function () {
  loadTodos();
  setupForm();
};

function loadTodos() {
  fetch(window.API_BASE + "/")
    .then(function (res) {
      return res.json();
    })
    .then(function (todos) {
      renderList(todos);
    })
    .catch(function (err) {
      console.error(err);
      list.innerHTML = '<div class="empty">読み込みに失敗しました。</div>';
    });
}

function setupForm() {
  form.onsubmit = function (e) {
    e.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    createTodo(text);
  };
}

function renderList(todos) {
  if (!Array.isArray(todos) || todos.length === 0) {
    list.innerHTML = '<div class="empty">まだタスクがありません。</div>';
    return;
  }

  list.innerHTML = "";
  todos.forEach(function (todo) {
    addItem(todo);
  });
}

function addItem(todo, prepend) {
  const div = document.createElement("div");
  div.className = "item";
  div.dataset.id = todo.id;

  const text = document.createElement("div");
  text.textContent = todo.content;
  if (todo.completed) {
    text.classList.add("done");
  }

  const btnBox = document.createElement("div");

  const toggleBtn = document.createElement("button");
  toggleBtn.type = "button";
  toggleBtn.className = "small";
  toggleBtn.textContent = todo.completed ? "戻す" : "完了";
  toggleBtn.onclick = function () {
    toggleTodo(todo, text, toggleBtn);
  };

  const delBtn = document.createElement("button");
  delBtn.type = "button";
  delBtn.className = "small delete";
  delBtn.textContent = "削除";
  delBtn.onclick = function () {
    deleteTodo(todo.id, div);
  };

  btnBox.appendChild(toggleBtn);
  btnBox.appendChild(delBtn);

  div.appendChild(text);
  div.appendChild(btnBox);

  if (prepend) {
    list.prepend(div);
  } else {
    list.appendChild(div);
  }
}

function createTodo(content) {
  fetch(window.API_BASE + "/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ content: content, deadline: null })
  })
    .then(function (res) {
      if (!res.ok) {
        throw new Error("create failed");
      }
      return res.json();
    })
    .then(function (todo) {
      const empty = list.querySelector(".empty");
      if (empty) {
        list.innerHTML = "";
      }
      addItem(todo, true);
      input.value = "";
    })
    .catch(function (err) {
      console.error(err);
      alert("作成に失敗しました");
    });
}

function toggleTodo(todo, textEl, btnEl) {
  const newCompleted = !todo.completed;

  fetch(window.API_BASE + "/" + todo.id, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      content: todo.content,
      completed: newCompleted,
      deadline: todo.deadline || null
    })
  })
    .then(function (res) {
      if (!res.ok) {
        throw new Error("toggle failed");
      }
      todo.completed = newCompleted;
      textEl.classList.toggle("done", newCompleted);
      btnEl.textContent = newCompleted ? "戻す" : "完了";
    })
    .catch(function (err) {
      console.error(err);
      alert("更新に失敗しました");
    });
}

function deleteTodo(id, el) {
  const ok = confirm("削除しますか？");
  if (!ok) return;

  fetch(window.API_BASE + "/" + id, {
    method: "DELETE"
  })
    .then(function (res) {
      if (res.status === 204) {
        el.remove();

        const any = document.querySelector("#list .item");
        if (!any) {
          list.innerHTML = '<div class="empty">まだタスクがありません。</div>';
        }
      } else {
        alert("削除に失敗しました");
      }
    })
    .catch(function (err) {
      console.error(err);
      alert("削除に失敗しました");
    });
}
