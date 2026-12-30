# Zoom lens, 9 elements, 5.97 to 16.89 mm, f/2.62 to 4.5

- lens: US6829102B2/embodiment-13
- source: US6829102B2
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.89
- f_number: 2.62 to 4.5
- half_field_deg: 39.22 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.89 mm at f/2.62 to 4.5, with a half field of 39.22 to 15.5 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.62 | 39.22 | 19.29 | 3.69 | 4.287 | 1.000339 |
| 2 | 10.05 | not given | not given | 7.51 | 8.58 | 4.703 | 1.000283 |
| 3 | 16.89 | 4.5 | 15.5 | 1.5 | 19.167 | 3.046 | 1.000201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.467 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 10.166 | 1.29 | air |  |
| 3 | 17.614 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.308 | 3.72 | air | asphere |
| 5 | 17.607 | 2.4 | 1.76182 / 26.61 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 22.999 | 1.64 | 1.6935 / 53.34 | element 4, asphere |
| 9 | -70.369 | 0.1 | air |  |
| 10 | 6.647 | 2.27 | 1.80518 / 25.46 | element 5 |
| 11 | 4.284 | 3.01 | 1.48749 / 70.44 | element 6 |
| 12 | 217.982 | 0.8 | 1.8061 / 33.27 | element 7 |
| 13 | 6.876 | 0.48 | air |  |
| 14 | 22.531 | 2.24 | 1.48749 / 70.44 | element 8 |
| 15 | -12.617 | d15 | air | asphere |
| 16 | 15.63 | 2.09 | 1.48749 / 70.44 | element 9, asphere |
| 17 | -9260.106 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.50415E-04 | -7.96879E-06 | 4.2696E-07 | -2.31083E-08 | 4.71718E-10 | -5.88042E-13 | -1.34984E-13 | 1.38887E-15 |
| 8 | 0 | -5.40074E-05 | 2.68871E-07 | -4.69765E-08 | 1.63234E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 4.35436E-06 | -2.32623E-06 | 1.07805E-07 | -1.44986E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | -4.43447E-05 | 6.39748E-06 | -2.821E-07 | 4.82472E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 16.89 | mm | 0.0676 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 of surface 4: the patent prints the exponent as "13-", with the minus sign behind the number.
