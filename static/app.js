function start() {
  fetch("/download", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      url: document.getElementById("url").value,
      format: document.getElementById("format").value
    })
  })
  .then(res => res.json())
  .then(data => {
    const id = data.id
    const interval = setInterval(() => {
      fetch(`/progress/${id}`)
        .then(r => r.json())
        .then(p => {
          document.getElementById("bar").style.width = p.progress
        })
    }, 500)
  })
}
