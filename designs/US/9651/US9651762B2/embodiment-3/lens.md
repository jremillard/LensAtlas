# Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9

- lens: US9651762B2/embodiment-3
- source: US9651762B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.76 to 170.79
- f_number: 2.88 to 3.9
- half_field_deg: 36.48 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 9.76 to 170.79
mm at f/2.88 to 3.9, with a half field of 36.48 to 2.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.085 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.76 | 2.88 | 36.48 | 1.54 | 65.5 | 25.17 | 1.52 | 2 |
| 2 | 100.6 | 3.77 | 4.66 | 54.49 | 12.56 | 5.39 | 8.14 | 15.17 |
| 3 | 170.79 | 3.9 | 2.75 | 62.4 | 4.65 | 5.26 | 12.32 | 11.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.015 | 2.5 | 1.8061 / 33.3 | element 1 |
| 2 | 82.674 | 10.01 | 1.497 / 81.5 | element 2 |
| 3 | -1180.111 | 0.17 | air |  |
| 4 | 91.547 | 6.24 | 1.497 / 81.5 | element 3 |
| 5 | 452.69 | 0.17 | air |  |
| 6 | 73.231 | 6.35 | 1.59522 / 67.7 | element 4 |
| 7 | 289.334 | d7 | air |  |
| 8 | -552.711 | 1.6 | 1.95375 / 32.3 | element 5 |
| 9 | 21.189 | 5.26 | air |  |
| 10 | -95.126 | 1 | 1.76385 / 48.5 | element 6 |
| 11 | 52.46 | 3.91 | air |  |
| 12 | -32.874 | 1 | 1.497 / 81.5 | element 7 |
| 13 | 2392.135 | 0.2 | air |  |
| 14 | 74.524 | 4.18 | 1.95906 / 17.5 | element 8 |
| 15 | -100.514 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.867 | 5.02 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -138.638 | 9.38 | air | asphere |
| 19 | 50.486 | 0.8 | 1.8061 / 33.3 | element 10 |
| 20 | 17.488 | 1.31 | air |  |
| 21 | 36.921 | 3 | 1.497 / 81.5 | element 11 |
| 22 | 154.038 | d22 | air |  |
| 23 | 24.037 | 5.98 | 1.55332 / 71.7 | element 12, asphere |
| 24 | -26.572 | 0.8 | 1.8061 / 33.3 | element 13 |
| 25 | -59.152 | d25 | air |  |
| 26 | 311.486 | 0.8 | 1.497 / 81.5 | element 14 |
| 27 | 20.348 | 23.05 | air |  |
| 28 | 19.996 | 3.25 | 1.497 / 81.5 | element 15 |
| 29 | 206.8 | 3 | air |  |
| 30 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | -4.46017 | 5.13497E-05 | -1.68389E-07 | 5.52911E-10 | -1.17587E-12 | -2.8529E-16 |
| 18 | 0 | 2.47543E-06 | 1.49942E-09 | -6.53645E-11 | 0 | 0 |
| 23 | 0.469311 | -6.13676E-06 | -2.14875E-08 | 1.96057E-10 | -9.58646E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 100.6 | mm | 0.402 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.33 | mm | 0.0503 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 170.79 | mm | 0.683 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.33 | mm | 0.0854 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
