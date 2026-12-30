# Infrared triplet for 3 to 12 um in one focus, TI-20, germanium and zinc selenide

- lens: US4999005A/table-1
- source: US4999005A
- example: Table 1, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

Three thin lenses of different materials close together. They bring all infrared light from 3 to 12
um to the same focus, so one lens serves both windows of the air at once.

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
| 1 | 479.82226 | 13.97 | 2.498100 | TI-20 (AMTIR-1) |
| 2 | -347.00693 | 0.127 | air |  |
| 3 | -337.41944 | 7.62 | 4.004312 | germanium |
| 4 | -447.06819 | 0.127 | air |  |
| 5 | -585.22641 | 6.35 | 2.406533 | zinc selenide |
| 6 | 1376.81005 | 520.69441 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 520.694 | mm | 3.385 | printed | last separation of the table, in inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 532.7 mm is calculated from the table.
- Check of the materials: with the indices of the database the image stays between 518.91 and 521.06
  mm behind the last surface for 3, 5, 8 and 12 um, as the patent promises. The printed distance is
  520.69 mm; the index of the glasses of 1989 is not known better than this.
- The patent gives inches. All lengths were multiplied by 25.4.
- The last row of the table (less than 0.003 inches) is a small shift of the focus and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
