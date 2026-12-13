export const $ = (id) => document.getElementById(id);

export const STONE_NAMES = { black: "чорні", white: "білі" };

export function showLobby(renderer, text) {
  renderer.clear();
  $("solo").hidden = $("pass").hidden = true;
  $("status").textContent = text;
  $("error").textContent = "";
}

export function otherPlayersHint(sizes) {
  if (sizes.length === 0) return "";

  let list = "";
  for (const size of sizes) {
    if (list) list += ", ";
    list += `${size[0]}x${size[1]}`;
  }
  if (sizes.length === 1) {
    return ` Кажуть, є гравець, що шукає гру на дошці: ${list}.`;
  }
  return ` Кажуть, є гравці, що шукають гру на дошках: ${list}.`;
}

export function describeGame({ players, you, turn, over, score, passed }) {
  const title = `${players.black} (чорні) проти ${players.white} (білі). `;

  if (over) {
    const winner = score.black > score.white ? "black" : "white"; //TODO mb
    return `${title}Кінець: ${score.black} : ${score.white}, перемогли ${STONE_NAMES[winner]}.`;
  }

  const pass = passed ? "Суперник пасує. " : "";
  const move = you === turn ? `Ваш хід` : "Хід суперника";
  return title + pass + move;
}
