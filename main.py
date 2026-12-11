def on_button_pressed_a():
    music.set_tempo(105)

    # Kde domov můj, kde domov můj?
    music.play_tone(523, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(784, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(523, music.beat(BeatFraction.QUARTER))
    music.play_tone(392, music.beat(BeatFraction.HALF))

    # Voda hučí po lučinách, bory šumí po skalinách,
    music.play_tone(392, music.beat(BeatFraction.QUARTER))
    music.play_tone(440, music.beat(BeatFraction.EIGHTH))
    music.play_tone(494, music.beat(BeatFraction.EIGHTH))
    music.play_tone(523, music.beat(BeatFraction.QUARTER))
    music.play_tone(587, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(587, music.beat(BeatFraction.QUARTER))

    # V sadě skví se jara květ, zemský ráj to na pohled!
    music.play_tone(523, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(784, music.beat(BeatFraction.QUARTER))
    music.play_tone(880, music.beat(BeatFraction.QUARTER))
    music.play_tone(784, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.HALF))

    # A to je ta krásná země, země česká, domov můj!
    music.play_tone(587, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(698, music.beat(BeatFraction.QUARTER))
    music.play_tone(659, music.beat(BeatFraction.QUARTER))
    music.play_tone(587, music.beat(BeatFraction.QUARTER))
    music.play_tone(523, music.beat(BeatFraction.QUARTER))
    music.play_tone(587, music.beat(BeatFraction.QUARTER))
    music.play_tone(523, music.beat(BeatFraction.HALF))

input.on_button_pressed(Button.A, on_button_pressed_a)