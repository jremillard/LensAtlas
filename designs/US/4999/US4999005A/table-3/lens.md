# Infrared telescope for 3 to 12 um in one focus, 4.5x

- lens: US4999005A/table-3
- source: US4999005A
- example: Table 3, in text.md
- type: infrared telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope for infrared cameras that can work from 3 to 12 um without refocusing. Parallel light
goes in and a parallel beam 4.5 times narrower comes out. Three lenses of three materials in front,
four small ones behind.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices at 10 um are those of the
  refractiveindex.info database: TI-20 taken as AMTIR-1 2.4981, TI-1173 as AMTIR-3 2.6022, germanium
  4.0043, zinc selenide 2.4065, zinc sulfide 2.2007.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 101.6.
- Half field: 3.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 376.74626 | 13.97 | 2.602153 | TI-1173 (AMTIR-3) |
| 2 | -306.10556 | 0.127 | air |  |
| 3 | -304.93081 | 10.16 | 4.004312 | germanium |
| 4 | -575.84264 | 0.127 | air |  |
| 5 | -913.67661 | 6.35 | 2.200658 | zinc sulfide |
| 6 | 1307.52901 | 303.59243 | air |  |
| 7 | 43.66387 | 10.16 | 2.602153 | TI-1173 (AMTIR-3) |
| 8 | 58.54573 | 3.07675 | air |  |
| 9 | 21.32406 | 4.572 | 2.200658 | zinc sulfide |
| 10 | 17.00454 | 15.96286 | air |  |
| 11 | infinity | 14.94373 | air |  |
| 12 | -27.37129 | 8.89 | 2.602153 | TI-1173 (AMTIR-3) |
| 13 | -33.08248 | 24.49932 | air |  |
| 14 | 275.41957 | 7.62 | 2.602153 | TI-1173 (AMTIR-3) |
| 15 | -118.0813 | 33.14898 | air |  |
| 16 | infinity | 33.86658 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from a pupil 33.87 mm behind the last surface | 4.5 |  | 0.05 | printed | text, "a 4.5 power angular magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves with -0.23 dioptres. The calculated magnification is -4.46; it
  changes by less than 0.01 from 3 to 12 um.
- The patent gives inches. All lengths were multiplied by 25.4.
- Surface 11 is a plane in air near the intermediate image. The last row is probably the exit pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.
