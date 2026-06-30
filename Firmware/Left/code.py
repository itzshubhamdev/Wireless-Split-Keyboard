import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation

from kmk.modules.split import Split, SplitType, SplitSide

keyboard = KMKKeyboard()

split = Split(split_type=SplitType.BLE, split_side=SplitSide.LEFT)
keyboard.modules.append(split)

keyboard.col_pins = (board.D21, board.D20, board.D19, board.D18, board.D15, board.D14, board.D16, board.D10)
keyboard.row_pins = (board.D2, board.D3, board.D4, board.D5, board.D6)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.keymap = [
  [
    KC.GRAVE, KC.N1, KC.N2, KC.N3, KC.N4, KC.N5, KC.N6, KC.N7,
    KC.TAB, KC.Q, KC.W, KC.E, KC.NO, KC.R, KC.T, KC.Y,
    KC.CAPSLOCK, KC.A, KC.S, KC.D, KC.NO, KC.F, KC.G, KC.H,
    KC.LSHIFT, KC.Z, KC.X, KC.C, KC.V, KC.B, KC.NO, KC.N,
    KC.LCTRL, KC.LGUI, KC.LALT, KC.NO, KC.PSCREEN, KC.NO, KC.SPACE, KC.NO
  ]
]

if __name__ == '__main__':
  keyboard.go()