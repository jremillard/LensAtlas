# Zoom lens, 17 elements, 12.28 to 98 mm, f/4.07

- lens: US10061106B2/example-9
- source: US10061106B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.28 to 98
- f_number: 4.07
- half_field_deg: 41.72 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.28 to 98 mm at f/4.07,
with a half field of 41.72 to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.28 | 4.07 | 41.72 | 0.6 | 35.79 | 2.51 | 5.48 |
| 2 | 34.62 | 4.07 | 16.875 | 22.15 | 11.86 | 10.97 | 12.59 |
| 3 | 98 | 4.07 | 6.05 | 53.23 | 1.3 | 19.04 | 12.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.862 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 67.725 | 7.14 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 59.563 | 5.29 | 1.497 / 81.54 | element 3 |
| 5 | 178.829 | d5 | air |  |
| 6 | 277.602 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.987 | 7.35 | air | asphere |
| 8 | -21.989 | 1.2 | 1.59282 / 68.62 | element 5 |
| 9 | 32.063 | 4.03 | 2.00069 / 25.46 | element 6 |
| 10 | -47.556 | 1.55 | air |  |
| 11 | -20.983 | 1.3 | 1.83481 / 42.73 | element 7 |
| 12 | -39.971 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 22.814 | 3.69 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 132.921 | 3.41 | air | asphere |
| 16 | 42.076 | 3.94 | 1.497 / 81.54 | element 9 |
| 17 | -47.024 | 0.5 | air |  |
| 18 | 44.313 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 14.663 | 3.76 | 1.497 / 81.54 | element 11 |
| 20 | 39.99 | 1.2 | air |  |
| 21 | 25.52 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 19.002 | 4.79 | 1.59201 / 67.02 | element 13 |
| 23 | -56.434 | d23 | air | asphere |
| 24 | 121.261 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 10.763 | 3.78 | 1.80809 / 22.76 | element 15 |
| 26 | 17.84 | d26 | air |  |
| 27 | 30 | 1.3 | 2.001 / 29.13 | element 16 |
| 28 | 19.143 | 10.34 | 1.51633 / 64.14 | element 17 |
| 29 | -30.227 | 11.61 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.57456E-06 | 7.02732E-08 | -2.65285E-10 | 4.2962E-13 |
| 7 | 0 | -1.96584E-05 | 1.15738E-08 | 3.66175E-10 | -8.43569E-13 |
| 14 | 0 | -9.11595E-06 | -3.53021E-08 | -3.79037E-10 | 0 |
| 15 | 0 | 1.5857E-05 | -4.11512E-08 | -4.06231E-10 | 0 |
| 23 | 0 | 9.20006E-06 | -6.86593E-10 | 0 | 0 |
| 29 | 0 | -2.51883E-07 | -4.61441E-08 | 5.59859E-11 | -4.61977E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.28 | mm | 0.0491 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 34.62 | mm | 0.138 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
