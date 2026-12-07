fetch("data.json")
.then(res => res.json())
.then(data => {

    document.getElementById("refreshDate")
      .innerText = data.lastRefresh;

    const federal =
      document.getElementById("federal");

    const state =
      document.getElementById("state");
      console.log(federal);
console.log(state);

    data.sources.forEach(source => {

        let section =
          source.group === "Federal"
            ? federal
            : state;

        section.innerHTML += `
            <div class="card">

                <h3>${source.name}</h3>

                <p>
                    Status:
                    <span class="${source.status.toLowerCase()}">
                    ${source.status}
                    </span>
                </p>

                <p>
                    Effective Date:
                    ${source.effectiveDate}
                </p>

                <p>
    Notes:
    ${source.notes}
</p>

<p>
    <a href="${source.url}"
       target="_blank">
       Open Source
    </a>
</p>

            </div>
        `;
    });
});