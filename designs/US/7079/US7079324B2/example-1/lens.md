# Zoom projection lens, 22.0 to 36.5 mm

- lens: US7079324B2/example-1
- source: US7079324B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for projectors with liquid crystal panels, with plastic aspheres. The table runs
from the screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d10 | d12 | d15 | d22 | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 2100 | 14.069 | 33.9164 | 25.7779 | 7.2136 | 0.9 | 1.85 |
| 2 | 2100 | 2.4 | 2.0357 | 37.9623 | 2.6045 | 36.8743 | 2.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.17797 | 2.1 | 1.80518 / 25.4 |  |
| 2 | 21.02255 | 6.8699 | air |  |
| 3 | 39.48183 | 3.1 | 1.52996 / 55.8 | asphere |
| 4 | 24.03284 | 11.1736 | air | asphere |
| 5 | -27.29939 | 1.75 | 1.48749 / 70.2 |  |
| 6 | -1618.318 | 1.5 | air |  |
| 7 | -265.48769 | 4.3994 | 1.83400 / 37.2 |  |
| 8 | -56.18928 | d8 | air |  |
| 9 | 139.879 | 4.7985 | 1.83400 / 37.2 |  |
| 10 | -107.50029 | d10 | air |  |
| 11 | 51.95061 | 4.576 | 1.60342 / 38.0 |  |
| 12 | 321.40468 | d12 | air |  |
| 13 | infinity | 1.6086 | air | aperture stop |
| 14 | -39.83686 | 1.5 | 1.75520 / 27.5 |  |
| 15 | -310.77422 | d15 | air |  |
| 16 | -372.48925 | 1.5 | 1.83400 / 37.2 |  |
| 17 | 34.47372 | 5.743 | 1.48749 / 70.2 |  |
| 18 | -101.37253 | 0.15 | air |  |
| 19 | 63.73334 | 7.8842 | 1.48749 / 70.2 |  |
| 20 | -43.26493 | 0.15 | air |  |
| 21 | -106.36784 | 4.15 | 1.52996 / 55.8 | asphere |
| 22 | -53.96491 | d22 | air | asphere |
| 23 | 57.67619 | 5.1699 | 1.48749 / 70.2 |  |
| 24 | -452.65497 | 1.45 | air |  |
| 25 | infinity | 55 | 1.84666 / 23.8 |  |
| 26 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 8.6222 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.86529 | -2.10552E-05 | 1.11564E-07 | -4.35408E-10 | 1.14943E-12 | -1.36179E-15 |
| 4 | -4.3291 | -3.04578E-06 | 4.22209E-08 | -3.68497E-10 | 1.21913E-12 | -1.83226E-15 |
| 21 | -65.86607 | -1.24675E-05 | 2.94309E-08 | -1.16213E-10 | 3.39774E-13 | -3.00719E-16 |
| 22 | -7.91329 | -1.00648E-05 | 1.52133E-08 | -6.09115E-11 | 1.87901E-13 | -1.40099E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22 | mm | 0.088 | printed | table header |
| f_2 | focal length | position 2 | 36.5 | mm | 0.088 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 39.879 for the radius of surface 9. It must be 139.879 (a lost digit): then both
  printed focal lengths come out and the image stays in one place at the printed distance. With
  39.879 the focal length is 59.
- The table of the spaces calls d15 and d22 by the names d17 and d24.
- The printed focal lengths are for a far object, the printed distance of the screen is 2.1 m. The
  image of the near screen lies 0.05 to 0.11 mm behind the printed panel distance, equally in both
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
