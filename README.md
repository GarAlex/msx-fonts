# MSX fonts: Cyrillic and other fonts for MSX

Russian (KOI-8) letters and a Russian keyboard for MSX machines whose ROM has other
letters, such as Arabic or Japanese ones. Also the fonts of other countries, or your own
font from a file. No ROM is changed.

- **`RUS.COM`**, 3 KB: only Russian, font and keyboard. Run it once in MSX-DOS 1. It works
  in MSX-DOS, in the programs you start and, if you then type `BASIC`, in BASIC too, until
  the next reset. It can be started from `AUTOEXEC.BAT`.
- **`FONT.COM`**, 16 KB: the full version, used in the same way. It has all the fonts below
  and loads font files.
- **`RUS.BIN`** and other `.BIN` files: for BASIC only, one font each: `BLOAD"RUS.BIN",R`,
  also from a program, which then goes on. Like `CLEAR`, it erases the variables, but only
  the first time.

## The CODE key

How to type the letters depends on the font:

| Font | CODE key (KANA on Japanese machines) |
|---|---|
| `RUS`, `FONT RU`, and any font with `K`, such as `FONT MY K` | Press it **once** to switch to Russian, and once more to switch back. |
| `FONT JP` | Press it **once** to switch to kana, and once more to switch back. |
| All other fonts | **Hold it down**, like SHIFT, and press a letter: CODE+A gives ä, CODE+U é, CODE+N ñ. |

The keyboard lamp for this key is on while Russian or kana is on.

Holding CODE is how a European MSX works; the symbols come from the BIOS of the machine, not
from these programs. The other fonts draw some of the codes differently, so with `BR`,
`HOTBIT` and `AR` you may see another symbol. On an Arabic machine, CODE normally switches to
Arabic. These programs turn that off, together with the rest of the Arabic text handling.

### Russian

The letters are placed as on a PC keyboard: Q W E R T Y gives й ц у к е н. CAPS and SHIFT
work. There is no ё. Code FF, where KOI-8 has capital Ъ, is a solid block, as in the
Yamaha: the BIOS uses it for the cursor.

### Kana

The keys are those of a Japanese (JIS) MSX: 3 E 4 5 6 give あ い う え お. SHIFT gives the small
kana and the punctuation. You get hiragana, or katakana with CAPS on. On a Japanese machine
its own BIOS does all this.

## Fonts

| MSX-DOS | Font | BASIC |
|---|---|---|
| `RUS` or `FONT RU` | Russian, with the Russian keyboard | `RUS.BIN` |
| `FONT INT` | International | `INT.BIN` |
| `FONT DIN` | German: International, but 0 with a dot | `DIN.BIN` |
| `FONT JP` | Japanese, with a kana keyboard | `JP.BIN` |
| `FONT AR` | Arabic (Sakhr AX-170) | `AR.BIN` |
| `FONT BR` | Brazilian (Gradiente) | `BR.BIN` |
| `FONT HOTBIT` | Brazilian (Sharp/Epcom Hotbit, version 1.2) | `HOTBIT.BIN` |
| `FONT MY` | your own font, from `MY.FNT` | see below |

- `FONT` alone shows this list.
- A font file has 2048 bytes: 256 characters, 8 bytes each. A file made with `BSAVE` works
  too. Give the full name if it does not end in `.FNT`: `FONT B:MY.DAT`.
- A font file changes only the letters. If it is a Russian (KOI-8) font, add `K` for the
  Russian keyboard: `FONT MY K`.
- Started again, `RUS` and `FONT` change the font at once, without a restart. The `.BIN`
  files do the same in BASIC.
- For BASIC, `tools/build.py MY.FNT MY.BIN` makes a `.BIN` from your own font; with
  `K` at the end it has the Russian keyboard.

`FONT AR` is for reading, not for typing: it shows the text of programs made for Arabic
machines. It does not join the letters or write from right to left. To type Arabic on an
Arabic machine, start it without these programs.

## How it works

The BIOS copies its letters to video memory from an address kept in RAM (CGPNT, F91Fh).
These programs point it to their own font. `RUS.COM` and `FONT.COM` lower the top of
memory, put 256 bytes of code and the chosen 2 KB font there, and start `MSXDOS.SYS` again
below it, so that file must be on the current drive. A `.BIN` does what `CLEAR n,address` does.

On Arabic machines it also switches off the Arabic text handling of the ROM, as the ROM
itself can do. On Japanese ones the Russian letters replace the kana.

## Limits

- MSX-DOS 2 is not supported.
- Programs with their own font, or with another Russian encoding, do not change.
- Programs and BASIC get about 2.5 to 3 KB less memory.
- With [Double Computer](https://github.com/GarAlex/msx-double-computer) it works in any
  order. Started after `DC` or `DCV`, it changes only the computer it is started on.

## Status

Version 0.2 adds the other fonts, font files, `FONT.COM` and the kana keyboard. It has been
tested in openMSX with the ROMs of the machines below, under MSX-DOS 1.03. `FONT.COM` also
works on a real Yamaha AX350II.

Version 0.1, Russian only: both programs work on a real Yamaha AX350II (Arabic), `RUS.COM`
in MSX-DOS 1 with a Russian version of Logo, and `RUS.BIN` in BASIC.

In openMSX both programs of 0.1 were tested with the ROMs of the AX350II, a Philips NMS 8250, a
Sony HB-F900 and a Japanese MSX2+, under MSX-DOS 1.03, and `RUS.COM` also under 1.L3. MSX1 has
not been tested.

## TODO

- The Thai and Korean fonts
- The font as editable text, to draw better letters. In SCREEN 0 only the left 6 of the 8
  dots are visible.
- ъ also on the `\` key, as on the Russian Yamaha (now it is only on `]`)

## Files

- `bin/`: the compiled programs, ready to copy to a disk
- `fonts/`: the fonts, 256 characters, 8 bytes each
- `RUS.MAC`: the source of `RUS.COM`, Z80 assembly for M80
- `FONT.MAC`, `CHOOSE.MAC`, `FONTS.MAC`: `FONT.COM`, its parameters, and the list of fonts
- `KANA.MAC`: the kana keyboard
- `BASIC.MAC`: the `.BIN` files
- `DOS.MAC`: the MSX-DOS part of both `.COM` programs
- `INSTALL.MAC`, `BLOCK.MAC`, `DEFS.MAC`: used by all: installation, the code that stays in
  memory, and addresses
- `tools/build.py`: `M80=/path/to/M80.COM tools/build.py` makes all programs in `build/`. To
  add a font to `FONT.COM`, put it into `fonts/` and its name into `FONTS.MAC`.

## Where the fonts come from

![The seven fonts](docs/fonts.png)

*Top: RU, INT, DIN, JP. Bottom: AR, BR, HOTBIT.*

They were read from the pictures of the page [MSX font](https://www.msx.org/wiki/MSX_font) in
the msx.org wiki, based on work by Gdx, Balloon and others. The letter shapes are those of
the makers of the machines. The Russian font is that of the Yamaha YIS-503IIIR and
YIS-805/128R2 ([picture](docs/MSX_font-RU.png)).

Some characters in the pictures are uneven, or one dot off. For those the standard shape or
place was used, after a comparison with ROMs: Philips NMS 8250 for INT, a Japanese MSX2+ for
JP and the Yamaha AX350II for AR. BR and HOTBIT could not be compared with a ROM.
