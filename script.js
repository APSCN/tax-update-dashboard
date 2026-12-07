fetch('data.json')
  .then(response => response.json())
  .then(data => {

    const dashboard =
      document.getElementById('dashboard');

    data.forEach(item => {

      dashboard.innerHTML += `
        <div class="card">
          <h2>${item.name}</h2>

          <p>Status:
          ${item.status}</p>

          <p>Last Checked:
          ${item.lastChecked}</p>

        </div>
      `;

    });

  });
  