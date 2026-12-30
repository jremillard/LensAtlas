# Zoom lens, 8 elements, 2.48 to 7.5 mm, f/1.35 to 1.93

- lens: US8928794B2/table-5
- source: US8928794B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.48 to 7.5
- f_number: 1.35 to 1.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 8 elements and 1 aspheric surface. The focal length is 2.48 to 7.5 mm at
f/1.35 to 1.93. The table gives 3 positions.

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
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d7 | d11 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.48 | 1.35 | 24.75 | 8.15 | 0.6 | 3.25 | 2.79 | 1.2465 |
| 2 | 4.32 | 1.48 | 9.57 | 5.54 | 0.4 | 3.55 | 5.29 | 1.24904 |
| 3 | 7.5 | 1.93 | 3.04 | 1.7 | 0.98 | 2.72 | 9.39 | 1.24533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.683 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 9.075 | 8.27 | air |  |
| 3 | -30.639 | 0.85 | 1.67790 / 55.3 | element 2 |
| 4 | 13.19 | 1 | air |  |
| 5 | 15.539 | 2.74 | 1.92286 / 18.9 | element 3 |
| 6 | 40.106 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 23.673 | 2.1 | 1.69350 / 53.2 | element 4, asphere |
| 9 | 43.821 | 0.4 | air |  |
| 10 | 15.18 | 3.79 | 1.59282 / 68.6 | element 5 |
| 11 | -18.44 | d11 | air |  |
| 12 | 12.203 | 3.2 | 1.69680 / 55.5 | element 6 |
| 13 | -19.139 | 0.7 | 1.72151 / 29.2 | element 7 |
| 14 | 6.799 | d14 | air |  |
| 15 | 13.812 | 2.2 | 1.59282 / 68.6 | element 8 |
| 16 | -29.951 | d16 | air |  |
| 17 | infinity | 2 | 1.52000 / 61.4 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -1.98534 | -1.31792E-04 | -3.36609E-07 | -9.73949E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.48 | mm | 0.00992 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 4.32 | mm | 0.0173 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 7.5 | mm | 0.03 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the half angles 75.6, 28.2 and 16.1 degrees with an image height of 3.00. In
  positions 2 and 3 traced rays reach only 2.1 mm at these angles, 0.7 of the image height; 3.00 mm
  needs 40.7 and 23.0 degrees. So the field is given as image height.
