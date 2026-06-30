import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation

from kmk.modules.split import Split, SplitType, SplitSide
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys

keyboard = KMKKeyboard()

split = Split(split_type=SplitType.BLE, split_side=SplitSide.RIGHT)
keyboard.modules.append(split)

encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)
keyboard.extensions.append(MediaKeys())

keyboard.col_pins = (board.D21, board.D20, board.D19, board.D18, board.D15, board.D14, board.D16, board.D10)
keyboard.row_pins = (board.D2, board.D3, board.D4, board.D5, board.D6)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

encoder_handler.pins = ((board.D1, board.D0, None),)

keyboard.keymap = [
  [
    KC.N8, KC.N9, KC.N0, KC.MINUS, KC.EQUAL, KC.BSPACE, KC.NO, KC.HOME,
    KC.U, KC.I, KC.O, KC.P, KC.LBRACKET, KC.RBRACKET, KC.BSLASH, KC.PGUP,
    KC.J, KC.K, KC.L, KC.SCOLON, KC.NO, KC.QUOTE, KC.ENTER, KC.PGDOWN,
    KC.M, KC.COMMA, KC.DOT, KC.SLASH, KC.RSHIFT, KC.UP, KC.NO, KC.END,
    KC.SPACE, KC.RALT, KC.RGUI, KC.NO, KC.RCTRL, KC.LEFT, KC.DOWN, KC.RIGHT 
  ]
]

encoder_handler.map = [
  KC.BRIGHTNESS_UP, KC.BRIGHTNESS_DOWN
]

if __name__ == '__main__':
  keyboard.go()
