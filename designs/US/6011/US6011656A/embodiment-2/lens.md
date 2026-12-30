# Wide zoom projection lens, 43 to 58 mm, F/2.5 to F/3

- lens: US6011656A/embodiment-2
- source: US6011656A
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

For a projector with liquid crystal panels: a large picture from a short distance. The table runs
from the screen to the panel. By the Industrial Technology Research Institute, Taiwan.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d11 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 2000 | 21.401 | 4 | 17.653 | 2.5 | 27.15 |
| 2 | 2000 | 8.59 | 26.13 | 8.33 | 3 | 20.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.81 | 2 | 1.793123 / 26.60 |  |
| 2 | 32.21 | 8.56 | air |  |
| 3 | 459.27 | 1.65 | 1.700293 / 58.72 |  |
| 4 | 66.01 | 0.3 | air |  |
| 5 | 41.21 | 3.78 | 1.856470 / 24.59 |  |
| 6 | 52.44 | d6 | air |  |
| 7 | 828 | 4.22 | 1.792987 / 26.99 |  |
| 8 | -122.09 | 26.15 | air |  |
| 9 | 73.27 | 11 | 1.489414 / 74.95 |  |
| 10 | -31.06 | 3 | 1.599718 / 41.00 |  |
| 11 | -55.54 | d11 | air |  |
| 12 | 53.24 | 11 | 1.856470 / 24.59 |  |
| 13 | 55.74 | 12.38 | air |  |
| 14 | -58.56 | 1.5 | 1.585376 / 42.76 |  |
| 15 | 58.56 | d15 | air |  |
| 16 | -153.15 | 1.8 | 1.856470 / 24.59 |  |
| 17 | 68 | 11.23 | 1.700293 / 58.72 |  |
| 18 | -68 | 0.3 | air |  |
| 19 | 160.09 | 6.93 | 1.700293 / 58.72 |  |
| 20 | -160.09 | 0.3 | air |  |
| 21 | 82.44 | 7.23 | 1.700293 / 58.72 |  |
| 22 | infinity | 9.5 | air |  |
| 23 | infinity | 40 | 1.519039 / 68.15 |  |
| 24 | infinity | 10 | air |  |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43 | mm | 0.17 | printed | Table 3 |
| f_2 | focal length | position 2 | 58.05 | mm | 0.17 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 26.401 for the space after surface 6 at the wide end. It must be 21.401: then the
  three spaces have the same sum at both ends, as in the first lens, and the printed focal length
  43.00 comes out.
- Surfaces 23 and 24 are the prism in front of the liquid crystal panels. The printed field, 54.3 to
  41.5 degrees, is the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
