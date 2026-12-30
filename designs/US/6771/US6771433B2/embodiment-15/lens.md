# Zoom lens, 7 elements, 4.33 to 10.28 mm, f/2.67 to 4.03

- lens: US6771433B2/embodiment-15
- source: US6771433B2
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.28
- f_number: 2.67 to 4.03
- half_field_deg: 40.31 to 18.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 7 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.28 mm at f/2.67 to 4.03, with a half field of 40.31 to 18.96 degrees. The table
gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.67 | 40.31 | 11.6 | 1.44 | 3.191 | 0.999848 |
| 2 | 6.64 | not given | not given | 5.42 | 5.04 | 2.996 | 1.000383 |
| 3 | 10.28 | 4.03 | 18.96 | 1.38 | 10.7 | 2.556 | 0.999718 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.287 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 7.548 | 0.9 | air |  |
| 3 | 14.553 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.429 | 1.45 | air | asphere |
| 5 | 9.086 | 2.11 | 1.72825 / 28.32 | element 3 |
| 6 | -123.655 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.316 | 2.25 | 1.744 / 44.9 | element 4, asphere |
| 9 | -545.787 | 0.47 | air |  |
| 10 | -38.991 | 1.18 | 1.80518 / 25.46 | element 5 |
| 11 | 4.987 | 0.19 | air |  |
| 12 | 6.737 | 2.27 | 1.5168 / 64.2 | element 6 |
| 13 | -11.295 | d13 | air | asphere |
| 14 | 13.622 | 1.73 | 1.48749 / 70.44 | element 7, asphere |
| 15 | -75.425 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.52226E-03 | -4.90276E-05 | -3.89047E-07 | 1.40729E-07 | -3.52907E-08 | 1.18808E-09 | 5.4284E-11 | -3.71221E-12 |
| 8 | 0 | -2.57172E-04 | -1.36917E-05 | 2.21542E-06 | -1.819E-07 | 0 | 0 | 0 | 0 |
| 13 | 0 | 8.29889E-04 | 4.54452E-05 | -2.92852E-07 | 3.36336E-07 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.39053E-04 | 2.27231E-05 | -1.86944E-06 | 6.13185E-08 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -3.71221E-12 |
| 8 | 0 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
