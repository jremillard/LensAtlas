# Wide zoom projection lens, 43 to 58 mm, F/2.5 to F/3

- lens: US6011656A/embodiment-1
- source: US6011656A
- example: Table 2, in text.md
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
| 1 | 2000 | 23.668 | 4 | 11.371 | 2.5 | 27.15 |
| 2 | 2000 | 8.08 | 25.32 | 5.64 | 3 | 20.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.5 | 2.15 | 1.700293 / 58.72 |  |
| 2 | 37.84 | 9.69 | air |  |
| 3 | infinity | 1.95 | 1.519036 / 68.22 |  |
| 4 | 73.42 | 0.3 | air |  |
| 5 | 50.13 | 3.4 | 1.769709 / 27.55 |  |
| 6 | 63.14 | d6 | air |  |
| 7 | 360.95 | 4.55 | 1.700293 / 58.72 |  |
| 8 | -123.43 | 35.88 | air |  |
| 9 | 60.6 | 1.5 | 1.856470 / 24.59 |  |
| 10 | 44.48 | 5.52 | 1.489414 / 74.95 |  |
| 11 | -78.69 | d11 | air |  |
| 12 | 32.82 | 10.92 | 1.856470 / 24.59 |  |
| 13 | 25.94 | 12.61 | air |  |
| 14 | -35.5 | 1.4 | 1.534743 / 51.39 |  |
| 15 | 317.16 | d15 | air |  |
| 16 | -158.15 | 1.56 | 1.813893 / 26.34 |  |
| 17 | 88.93 | 10.55 | 1.489414 / 74.95 |  |
| 18 | -49.29 | 0.3 | air |  |
| 19 | 204.57 | 7.51 | 1.700293 / 58.72 |  |
| 20 | -96.21 | 0.3 | air |  |
| 21 | 84.12 | 7.52 | 1.700293 / 58.72 |  |
| 22 | -643.38 | 8 | air |  |
| 23 | infinity | 40 | 1.519039 / 68.15 |  |
| 24 | infinity | 10 | air |  |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 43 | mm | 0.17 | printed | Table 2 |
| f_2 | focal length | position 2 | 58.05 | mm | 0.17 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 30.60 for the radius of surface 9. It must be 60.60: then both printed focal
  lengths come out exactly and the image falls on the last surface at both ends of the zoom, just as
  in the second lens. With 30.60 the image is 70 to 100 mm away.
- The text prints 1.1813893 as an index. It stands for 1.813893.
- Surfaces 23 and 24 are the prism in front of the liquid crystal panels. The printed field, 54.3 to
  41.5 degrees, is the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
