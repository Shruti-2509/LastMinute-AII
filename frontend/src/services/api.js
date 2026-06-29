const BASE_URL = "http://127.0.0.1:5000";

export async function prioritizeTasks(tasks) {
  const response = await fetch(`${BASE_URL}/prioritize`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ tasks }),
  });

  const data = await response.json();
  return data.result;
}