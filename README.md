# RUS: Cyrillic for MSX

Russian (KOI-8) letters and a Russian keyboard for MSX machines whose ROM has other
letters, such as Arabic or Japanese ones. No ROM is changed.

- **`RUS.COM`**: run it once in MSX-DOS 1. It works in MSX-DOS, in the programs you
  start and, if you then type `BASIC`, in BASIC too, until the next reset. It can be
  started from `AUTOEXEC.BAT`.
- **`RUS.BIN`**: for BASIC only: `BLOAD"RUS.BIN",R`, also from a program, which then goes
  on. Like `CLEAR`, it erases the variables.

The CODE key (KANA on Japanese machines) switches between Latin and Russian. The letters
are placed as on a PC keyboard: Q W E R T Y gives й ц у к е н. CAPS and SHIFT work. There
is no ё. Code FF, where KOI-8 has capital Ъ, is a solid block, as in the Yamaha: the BIOS
uses it for the cursor.

## How it works

The BIOS copies its letters to video memory from an address kept in RAM (CGPNT, F91Fh).
RUS points it to its own font. `RUS.COM` lowers the top of memory, puts 256 bytes of code
and the 2 KB font there, and starts `MSXDOS.SYS` again below it, so that file must be on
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

Version 0.1. Both programs work on a real Yamaha AX350II (Arabic): `RUS.COM` in MSX-DOS 1
with a Russian version of Logo, and `RUS.BIN` in BASIC.

In openMSX both programs were tested with the ROMs of the AX350II, a Philips NMS 8250, a
Sony HB-F900 and a Japanese MSX2+, under MSX-DOS 1.03, and `RUS.COM` also under 1.L3. MSX1 has
not been tested.

## TODO

- A general loader, with the font and the keyboard of a country in a file, so programs
  written for one country's MSX can be used on another: Russian, International, Japanese,
  Brazilian and others. Then this repository gets a more general name.
- Load only a font from the disk, `MY.FNT` (2048 bytes)
- The font as editable text, to draw better letters. In SCREEN 0 only the left 6 of the 8
  dots are visible.
- ъ also on the `\` key, as on the Russian Yamaha (now it is only on `]`)

## Files

- `bin/RUS.COM`, `bin/RUS.BIN`: the compiled programs, ready to copy to a disk
- `RUS.MAC`: the source of both programs, Z80 assembly for M80
- `YAMAHA.FNT`: the font of the Russian Yamaha YIS-503IIIR and YIS-805/128R2, all 256
  characters, 8 bytes each
- `build.sh`: `M80=/path/to/M80.COM ./build.sh` makes `build/RUS.COM` and `build/RUS.BIN`

## Font

![Character set of the Russian Yamaha](docs/MSX_font-RU.png)

*Picture: [MSX font](https://www.msx.org/wiki/MSX_font), msx.org wiki*

`YAMAHA.FNT` was read from this picture, not from a ROM. The letter
shapes are Yamaha's. In six symbols (09, 0A, 0B, 0C, 0F and 18) the picture is uneven or
shifted, so the standard MSX shapes are used there.
