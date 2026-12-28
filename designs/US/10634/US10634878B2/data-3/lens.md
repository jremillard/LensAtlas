# Zoom lens, 9 elements, 15.46 to 44.06 mm, f/2.88 to 5.77

- lens: US10634878B2/data-3
- source: US10634878B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.46 to 44.06
- f_number: 2.88 to 5.77
- half_field_deg: 38.01 to 16.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 7 aspheric surfaces. The focal length is 15.46 to 44.06 mm at
f/2.88 to 5.77, with a half field of 38.01 to 16.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 15.46 | 2.88 | 38.01 | 22.06 | 2 | 7.59 | 8.08 |
| 2 | 25.98 | 4 | 27.34 | 10.86 | 0.31 | 18.79 | 6.48 |
| 3 | 44.06 | 5.77 | 16.96 | 2.05 | 0.95 | 35.69 | 5.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.354 | 0.85 | 1.95375 / 32.3 | element 1 |
| 2 | 15.365 | 4.4 | air |  |
| 3 | 68.69 | 1.4 | 1.58254 / 59.4 | element 2, asphere |
| 4 | 32.643 | 0.15 | air | asphere |
| 5 | 22.569 | 2.11 | 1.95906 / 17.5 | element 3 |
| 6 | 46.608 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 13.458 | 2.6 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -268.733 | 0.35 | air | asphere |
| 10 | 23.54 | 3.15 | 2.001 / 29.1 | element 5 |
| 11 | -12.32 | 0.82 | 1.85478 / 24.8 | element 6 |
| 12 | 10.262 | 2 | air |  |
| 13 | infinity | 3.71 | air |  |
| 14 | -53.517 | 1.47 | 1.76802 / 49.2 | element 7 |
| 15 | -21.12 | 2.65 | air | asphere |
| 16 | -31.732 | 0.7 | 1.8061 / 33.3 | element 8 |
| 17 | -142.834 | d17 | air |  |
| 18 | -50.467 | 3.6 | 1.5316 / 55.8 | element 9, asphere |
| 19 | -17.585 | d19 | air | asphere |
| 20 | infinity | 1.33 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.8333E-05 | -1.60396E-07 | 1.25292E-09 | 0 |
| 4 | 0 | -4.47779E-05 | -3.18998E-07 | 3.12463E-09 | -7.99987E-12 |
| 8 | 0 | -5.35647E-05 | -5.56536E-07 | -6.46988E-09 | 0 |
| 9 | 0 | 4.12119E-05 | -4.95645E-07 | 0 | 0 |
| 15 | 0 | 3.55964E-05 | 5.5956E-07 | -8.33974E-10 | 0 |
| 18 | 0 | -2.26492E-05 | 1.83959E-08 | 0 | 0 |
| 19 | 0 | 4.5829E-05 | -1.14816E-07 | 4.13267E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.46 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.46 | mm | 0.0378 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 25.98 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.86 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 44.06 | mm | 0.176 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.46 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
