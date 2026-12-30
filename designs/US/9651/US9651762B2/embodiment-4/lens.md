# Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9

- lens: US9651762B2/embodiment-4
- source: US9651762B2
- example: Embodiment 4, in text.md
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
| 1 | 9.76 | 2.88 | 36.48 | 1.53 | 61.49 | 21.95 | 1.53 | 2 |
| 2 | 99.95 | 3.77 | 4.69 | 52.56 | 10.46 | 5.09 | 7.06 | 13.33 |
| 3 | 170.79 | 3.9 | 2.75 | 60.18 | 2.83 | 4.75 | 11.86 | 8.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.7 | 2.5 | 1.8061 / 33.3 | element 1 |
| 2 | 78.174 | 10.38 | 1.497 / 81.5 | element 2 |
| 3 | -1399.22 | 0.17 | air |  |
| 4 | 91.967 | 5.88 | 1.497 / 81.5 | element 3 |
| 5 | 389.034 | 0.17 | air |  |
| 6 | 69.802 | 6.75 | 1.59522 / 67.7 | element 4 |
| 7 | 314.192 | d7 | air |  |
| 8 | -476.544 | 1.6 | 1.95375 / 32.3 | element 5 |
| 9 | 21.088 | 5 | air |  |
| 10 | -111.384 | 1 | 1.76385 / 48.5 | element 6 |
| 11 | 44.791 | 3.95 | air |  |
| 12 | -33.633 | 1 | 1.497 / 81.5 | element 7 |
| 13 | 1428.312 | 0.2 | air |  |
| 14 | 67.472 | 4.14 | 1.95906 / 17.5 | element 8 |
| 15 | -110.897 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 19.52 | 4.8 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -147.905 | 8.83 | air | asphere |
| 19 | 46.219 | 0.8 | 1.8061 / 33.3 | element 10 |
| 20 | 16.255 | 1.23 | air |  |
| 21 | 32.953 | 3 | 1.497 / 81.5 | element 11 |
| 22 | 249.227 | d22 | air |  |
| 23 | 22.434 | 5.78 | 1.55332 / 71.7 | element 12, asphere |
| 24 | -26.445 | 0.8 | 1.8061 / 33.3 | element 13 |
| 25 | -65.356 | d25 | air |  |
| 26 | 390.954 | 0.8 | 1.497 / 81.5 | element 14 |
| 27 | 18.413 | 20.2 | air |  |
| 28 | 20.756 | 3.21 | 1.497 / 81.5 | element 15 |
| 29 | 629.234 | 3 | air |  |
| 30 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | -4.3842 | 6.16203E-05 | -2.25115E-07 | 7.6065E-10 | -1.43164E-12 | -3.13532E-15 |
| 18 | 0 | 2.58858E-06 | -2.46758E-10 | -1.24511E-10 | 0 | 0 |
| 23 | 0.522433 | -6.55339E-06 | -1.37813E-08 | -1.87726E-11 | 6.4005E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 99.95 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.33 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 170.79 | mm | 0.683 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.33 | mm | 0.0854 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
