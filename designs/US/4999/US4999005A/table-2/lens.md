# Infrared triplet for 3 to 12 um in one focus, TI-1173, germanium and zinc sulfide

- lens: US4999005A/table-2
- source: US4999005A
- example: Table 2, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

The same idea with other materials: three lenses that bring all infrared light from 3 to 12 um to
the same focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices at 10 um are those of the
  refractiveindex.info database: TI-20 taken as AMTIR-1 2.4981, TI-1173 as AMTIR-3 2.6022, germanium
  4.0043, zinc selenide 2.4065, zinc sulfide 2.2007.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.41773 | 12.7 | 2.602153 | TI-1173 (AMTIR-3) |
| 2 | -5346.88898 | 2.54 | air |  |
| 3 | -3090.85132 | 12.7 | 4.004312 | germanium |
| 4 | 883.91594 | 2.54 | air |  |
| 5 | 624.87581 | 12.7 | 2.200658 | zinc sulfide |
| 6 | 270.73581 | 259.35602 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 259.356 | mm | 1.686 | printed | last separation of the table, in inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 305.7 mm is calculated from the table.
- Check of the materials: with the indices of the database the image stays between 260.08 and 260.34
  mm behind the last surface for 3, 5, 8 and 12 um, as the patent promises. The printed distance is
  259.36 mm; the index of the glasses of 1989 is not known better than this.
- The patent gives inches. All lengths were multiplied by 25.4.
- The last row of the table (less than 0.003 inches) is a small shift of the focus and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
