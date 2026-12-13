export class BoardRenderer {
  #canvas;
  #ctx;
  #state = null;
  #lastPlacedStone = null;

  constructor(canvas, onMoveAttempt) {
    this.#canvas = canvas;
    this.#ctx = canvas.getContext("2d");
    canvas.onclick = (event) => {
      if (!this.#state || this.#state.over) return;
      const [boardWidth, boardHeight] = this.#state.size;

      // рахуємо найближчу клітину до місця кліку
      const box = canvas.getBoundingClientRect(); //TODO split mb
      const x = Math.floor((event.clientX - box.left) / box.width * boardWidth);
      const y = Math.floor((event.clientY - box.top) / box.height * boardHeight);

      onMoveAttempt(x, y);
    };
  }

  get isItOver() {
    return this.#state !== null && this.#state.over;
  }

  show(state) {
    const [width, height] = state.size;
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const newStone = state.board[y][x];
        const oldStone = this.#state?.board[y][x];
        if (newStone && newStone !== oldStone) {
          this.#lastPlacedStone = { x, y };
        }
      }
    }
    this.#state = state;
    this.#canvas.hidden = false;
    this.#render();
  }

  clear() {
    this.#state = null;
    this.#lastPlacedStone = null;
    this.#canvas.hidden = true;
  }

  #circle(x, y, r, color) {
    this.#ctx.beginPath();
    this.#ctx.arc(x, y, r, 0, 2 * Math.PI);
    this.#ctx.fillStyle = color;
    this.#ctx.fill();
  }

  #line(x1, y1, x2, y2) {
    this.#ctx.beginPath();
    this.#ctx.moveTo(x1, y1);
    this.#ctx.lineTo(x2, y2);
    this.#ctx.stroke();
  }


  #getStep() {
    return this.#canvas.width / this.#state.size[0];
  }

  // index to position on "real" board
  #pos = (index) => {
    const stepBetweenLines = this.#getStep();
    return stepBetweenLines / 2 + index * stepBetweenLines;
  };

  #drawGrid(width, height) {
    const pos = this.#pos;
    this.#ctx.strokeStyle = "#000000";
    this.#ctx.lineWidth = 3; // TODO: account for lineWidth

    for (let y = 0; y < height; y++) this.#line(pos(0), pos(y), pos(width - 1), pos(y));
    for (let x = 0; x < width; x++) this.#line(pos(x), pos(0), pos(x), pos(height - 1));
  }

  #drawStones() {
    const pos = this.#pos;
    const radius = this.#getStep() * 0.45;
    const { size: [width, height], board } = this.#state;

    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const stone = board[y][x];
        if (stone) this.#circle(pos(x), pos(y), radius, stone === "black" ? "#000000" : "#ffffff");
      }
    }
  }

  #drawLastStone() {
    if (!this.#lastPlacedStone) return;
    const { x, y } = this.#lastPlacedStone;
    this.#circle(this.#pos(x), this.#pos(y), this.#getStep() * 0.15, "#ff0000");
  }

  #render() {
    const { size: [width, height] } = this.#state;
    this.#canvas.height = this.#getStep() * height;

    this.#drawGrid(width, height);
    this.#drawStones();
    this.#drawLastStone();
  }
}
