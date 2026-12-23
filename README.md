# RUS: Cyrillic and other fonts for MSX

Russian (KOI-8) letters and a Russian keyboard for MSX machines whose ROM has other
letters, such as Arabic or Japanese ones. It can also load the fonts of other countries,
or your own font from a file. No ROM is changed.

- **`RUS.COM`**: run it once in MSX-DOS 1. It works in MSX-DOS, in the programs you
  start and, if you then type `BASIC`, in BASIC too, until the next reset. It can be
  started from `AUTOEXEC.BAT`.
- **`RUS.BIN`**: for BASIC only: `BLOAD"RUS.BIN",R`, also from a program, which then goes
  on. Like `CLEAR`, it erases the variables, but only the first time.

The CODE key (KANA on Japanese machines) switches between Latin and Russian. The letters
are placed as on a PC keyboard: Q W E R T Y gives й ц у к е н. CAPS and SHIFT work. There
is no ё. Code FF, where KOI-8 has capital Ъ, is a solid block, as in the Yamaha: the BIOS
uses it for the cursor.

## Other fonts

| Command | Font | In BASIC |
|---|---|---|
| `RUS` | Russian, with the Russian keyboard | `RUS.BIN` |
| `RUS INT` | International | `INT.BIN` |
| `RUS DIN` | German: International, but 0 with a dot | `DIN.BIN` |
| `RUS JP` | Japanese | `JP.BIN` |
| `RUS AR` | Arabic (Sakhr AX-170) | `AR.BIN` |
| `RUS BR` | Brazilian (Gradiente) | `BR.BIN` |
| `RUS HOTBIT` | Brazilian (Sharp/Epcom Hotbit, version 1.2) | `HOTBIT.BIN` |
| `RUS MY` | your own font, from `MY.FNT` | see below |

- `RUS ?` shows this list.
- A font file has 2048 bytes: 256 characters, 8 bytes each. A file made with `BSAVE` works
  too. Give the full name if it does not end in `.FNT`: `RUS B:MY.DAT`.
- Only the Russian font comes with the Russian keyboard. For another KOI-8 font add `K`:
  `RUS MY K`.
- Started again, `RUS` changes the font at once, without a restart. The `.BIN` files do
  the same in BASIC.
- For BASIC, `tools/build.py MY.FNT MY.BIN` makes a `.BIN` from your own font; with `K` at
  the end the Russian keyboard is on.

Only the letters change. The other fonts have no keyboard of their own, and Arabic is not
joined or written from right to left. On an Arabic machine, use its own ROM for Arabic.

## How it works

The BIOS copies its letters to video memory from an address kept in RAM (CGPNT, F91Fh).
RUS points it to its own font. `RUS.COM` lowers the top of memory, puts 256 bytes of code
and the chosen 2 KB font there, and starts `MSXDOS.SYS` again below it, so that file must be on
the current drive. `RUS.BIN` does what `CLEAR n,address` does.

On Arabic machines it also switches off the Arabic text handling of the ROM, as the ROM
itself can do. On Japanese ones the Russian letters replace the kana.

## Limits

- MSX-DOS 2 is not supported.
- Programs with their own font, or with another Russian encoding, do not change.
- Programs and BASIC get about 2.5 to 3 KB less memory.
- With Double Computer it works in any
  order. Started after `DC` or `DCV`, it changes only the computer it is started on.

## Status

Version 0.2 adds the other fonts and font files. It has been tested in openMSX only, with
the ROMs of the machines below, under MSX-DOS 1.03.

Version 0.1, Russian only: both programs work on a real Yamaha AX350II (Arabic), `RUS.COM`
in MSX-DOS 1 with a Russian version of Logo, and `RUS.BIN` in BASIC.

In openMSX both programs of 0.1 were tested with the ROMs of the AX350II, a Philips NMS 8250, a
Sony HB-F900 and a Japanese MSX2+, under MSX-DOS 1.03, and `RUS.COM` also under 1.L3. MSX1 has
not been tested.

## TODO

- The keyboards of the other countries. Then this repository gets a more general name.
- The Thai and Korean fonts
- The font as editable text, to draw better letters. In SCREEN 0 only the left 6 of the 8
  dots are visible.
- ъ also on the `\` key, as on the Russian Yamaha (now it is only on `]`)

## Files

- `bin/`: the compiled programs, ready to copy to a disk. `RUS.COM` has all fonts in it.
- `fonts/`: the fonts, 256 characters, 8 bytes each
- `RUS.MAC`, `CHOOSE.MAC`, `FONTS.MAC`: the source of `RUS.COM`, Z80 assembly for M80: the
  program, its parameters, and the list of fonts in it
- `RUSBIN.MAC`: the source of the `.BIN` files
- `INSTALL.MAC`, `BLOCK.MAC`, `DEFS.MAC`: used by both: installation, the code that stays in
  memory, and addresses
- `tools/build.py`: `M80=/path/to/M80.COM tools/build.py` makes all programs in `build/`. To
  add a font to `RUS.COM`, put it into `fonts/` and its name into `FONTS.MAC`.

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
