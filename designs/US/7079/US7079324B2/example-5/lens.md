# Zoom projection lens, 23.4 to 34.4 mm

- lens: US7079324B2/example-5
- source: US7079324B2
- example: Table 9, in text.md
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

| position | object distance | d8 | d10 | d12 | d22 | F-number |
|---|---|---|---|---|---|---|
| 1 | 2100 | 9.1893 | 28.0476 | 26.3825 | 0.9 | 1.85 |
| 2 | 2100 | 0.5 | 1 | 30.9454 | 32.074 | 2.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.69873 | 2.6 | 1.80518 / 25.4 |  |
| 2 | 20.72632 | 7.3389 | air |  |
| 3 | 43.3722 | 3.3 | 1.52996 / 55.8 | asphere |
| 4 | 23.93318 | 11.2533 | air | asphere |
| 5 | -25.69109 | 1.8983 | 1.48749 / 70.2 |  |
| 6 | -268.94696 | 1.5 | air |  |
| 7 | -202.20306 | 5 | 1.83400 / 37.2 |  |
| 8 | -46.3916 | d8 | air |  |
| 9 | 82.55475 | 4.0157 | 1.83400 / 37.2 |  |
| 10 | infinity | d10 | air |  |
| 11 | 56.7807 | 4.8519 | 1.64769 / 33.8 |  |
| 12 | -825.1516 | d12 | air |  |
| 13 | infinity | 1.8206 | air | aperture stop |
| 14 | -34.17057 | 1.5 | 1.75520 / 27.5 |  |
| 15 | -175.55047 | 5.5439 | air |  |
| 16 | -100.03237 | 1.7 | 1.83400 / 37.2 |  |
| 17 | 37.6337 | 5.9 | 1.48749 / 70.2 |  |
| 18 | -75.91589 | 0.63 | air |  |
| 19 | 65.02211 | 7.9998 | 1.48749 / 70.2 |  |
| 20 | -38.56084 | 0.6135 | air |  |
| 21 | -94.5781 | 4.15 | 1.52996 / 55.8 | asphere |
| 22 | -51.82303 | d22 | air | asphere |
| 23 | 56.4896 | 5.8646 | 1.48749 / 70.2 |  |
| 24 | -226.3227 | 1.45 | air |  |
| 25 | infinity | 64 | 1.84666 / 23.8 |  |
| 26 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 5.8 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.86529 | -1.98616E-05 | 1.04606E-07 | -4.13759E-10 | 1.12382E-12 | -1.35302E-15 |
| 4 | -4.3291 | -1.46656E-06 | 2.96844E-08 | -3.1435E-10 | 1.09785E-12 | -1.73923E-15 |
| 21 | -65.86607 | -1.32936E-05 | 3.7704E-08 | -1.1331E-10 | 3.75335E-13 | -3.7347E-16 |
| 22 | -7.91329 | -8.43109E-06 | 1.51489E-08 | -3.51631E-11 | 1.84823E-13 | -1.61827E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.4 | mm | 0.0936 | printed | table header |
| f_2 | focal length | position 2 | 34.4 | mm | 0.0936 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a dash before three thicknesses: -4.0157 (surface 9), -1.8206 (stop) and -5.8646
  (surface 23). They are no minus signs: with plus values both printed focal lengths come out and
  the image stays in one place, close to the printed distance.
- The printed focal lengths are for a far object, the printed distance of the screen is 2.1 m. The
  image of the near screen lies 0.05 to 0.11 mm behind the printed panel distance, equally in both
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
