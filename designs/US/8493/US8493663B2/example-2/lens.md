# Wide projection lens, 11.1 mm, f/2

- lens: US8493663B2/example-2
- source: US8493663B2
- example: Numerical Example 2, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.1
- f_number: 2
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide projection lens by Canon for liquid crystal projectors, traced from the screen. The long
glass blocks behind it combine the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1050 from surface 1.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.28 | 6 | 1.834 / 37.2 | element 1 |
| 2 | 74.63 | 15.54 | air |  |
| 3 | 289.88 | 8.39 | 1.497 / 81.6 | element 2 |
| 4 | -593.08 | 0.1 | air |  |
| 5 | 64.56 | 6.5 | 1.699 / 30.1 | element 3, asphere |
| 6 | 79.91 | 3 | 1.773 / 49.6 | element 4 |
| 7 | 29.26 | 12.28 | air |  |
| 8 | 141.11 | 2.2 | 1.773 / 49.6 | element 5 |
| 9 | 27.15 | 12.46 | air |  |
| 10 | -68.35 | 6.27 | 1.532 / 48.9 | element 6 |
| 11 | -32.28 | 2.5 | 1.788 / 47.4 | element 7 |
| 12 | 278.14 | 14.55 | air |  |
| 13 | -1177.44 | 3.5 | 1.923 / 18.9 | element 8 |
| 14 | 49.58 | 11.46 | 1.805 / 25.4 | element 9 |
| 15 | -140.69 | 0.1 | air |  |
| 16 | 97.9 | 13.66 | 1.654 / 39.7 | element 10 |
| 17 | -70.96 | 58.65 | air |  |
| 18 | 37.37 | 5.93 | 1.613 / 37.0 | stop, element 11 |
| 19 | -36.62 | 1.5 | 1.773 / 49.6 | element 12 |
| 20 | 16 | 5.52 | 1.699 / 30.1 | element 13 |
| 21 | 48.8 | 11.92 | air |  |
| 22 | 37.43 | 7.6 | 1.487 / 70.2 | element 14 |
| 23 | -45.91 | 3 | 1.883 / 40.8 | element 15 |
| 24 | 35.73 | 12.45 | 1.497 / 81.6 | element 16 |
| 25 | -24.15 | 0.1 | air |  |
| 26 | -33.72 | 1.9 | 1.883 / 40.8 | element 17 |
| 27 | 38.88 | 7.67 | 1.729 / 54.7 | element 18 |
| 28 | -200 | 0.1 | air |  |
| 29 | 88.99 | 7.6 | 1.583 / 59.4 | element 19, asphere |
| 30 | -59.68 | 0.1 | air | asphere |
| 31 | 171.66 | 12.46 | 1.497 / 81.6 | element 20 |
| 32 | -38.49 | 2.5 | air |  |
| 33 | infinity | 43 | 1.517 / 64.2 | element 21 |
| 34 | infinity | 5 | air |  |
| 35 | infinity | 23 | 1.805 / 25.4 | element 22 |
| 36 | infinity | 6.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.409E-06 | -5.777E-10 | 5.989E-13 | -7.832E-17 |
| 29 | 0 | -5.806E-07 | 1.215E-09 | -1.591E-12 | -1.461E-15 |
| 30 | 0 | 4.859E-06 | 2.3E-09 | 1.646E-12 | -5.258E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.1 | mm | 0.18 | printed | lens table of Numerical Example 2 in text.md |
| im | paraxial image distance from the last surface |  | 6.51 | mm | 0.17 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, and the focal lengths of the text are rounded.
- The focal length of the table is 11.24 mm, the patent prints 11.1 mm: the indices are printed with
  three decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
