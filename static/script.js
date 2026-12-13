import { BoardRenderer } from "/static/board-renderer.js";
import { $, showLobby, describeGame, otherPlayersHint } from "/static/ui.js";

const socket = io();
const renderer = new BoardRenderer($("board"), (x, y) => socket.emit("move", { x, y }));

$("form").onsubmit = (event) => {
  event.preventDefault(); // щоб не релодало сторінку
  showLobby(renderer, "Шукаємо суперника...");
  const [width, height] = $("size").value.split("x");
  socket.emit("find_game", {
    nickname: $("nickname").value,
    size: [Number(width), Number(height)],
  });
};

socket.on("searching", ({ size, others }) => {
  $("status").textContent = `У пошуку на ${size[0]}x${size[1]}: 0 людей. Зачекайте.${otherPlayersHint(others)}`;
  $("solo").hidden = false;
});

socket.on("state", (state) => {
  renderer.show(state);
  $("solo").hidden = true;
  $("pass").hidden = state.over;
  $("pass").disabled = state.you !== state.turn;
  $("status").textContent = describeGame(state);
  $("error").textContent = "";
});

socket.on("opponent_left", () => {
  if (renderer.isItOver) return;
  showLobby(renderer, "Суперник вийшов");
});

socket.on("error_msg", (text) => ($("error").textContent = text));

socket.on("disconnect", () => showLobby(renderer, "Зв'язок із сервером втрачено"));


$("solo").onclick = () => socket.emit("play_solo");

$("pass").onclick = () => socket.emit("move", { pass: true });

$("playTab").onclick = () => {
  $("play").hidden = false;
  $("rules").hidden = true;
  $("about").hidden = true;
};

$("rulesTab").onclick = () => {
  $("play").hidden = true;
  $("rules").hidden = false;
  $("about").hidden = true;
};

$("aboutTab").onclick = () => {
  $("play").hidden = true;
  $("rules").hidden = true;
  $("about").hidden = false;
};
