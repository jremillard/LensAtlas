# Zoom lens, 16 elements, 18.5 to 137.2 mm, f/3.58 to 5.85

- lens: US11635603B2/example-2
- source: US11635603B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.2
- f_number: 3.58 to 5.85
- half_field_deg: 39.05 to 5.785
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
and manufacturing method for variable power optical system". It has 16 elements and 3 aspheric
surfaces. The focal length is 18.5 to 137.2 mm at f/3.58 to 5.85, with a half field of 39.05 to
5.785 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.58 | 39.05 | 1.5 | 2.837 | 24.771 | 10.025 | 38.020873 |
| 2 | 70.5 | 5.44 | 11.21 | 26.692 | 4.356 | 7.722 | 5.509 | 74.582099 |
| 3 | 137.2 | 5.85 | 5.785 | 40.261 | 7.527 | 3 | 5 | 82.02042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.0175 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 64.9243 | 8.1 | 1.59319 / 67.9 | element 2 |
| 3 | -376.0612 | 0.1 | air |  |
| 4 | 53.578 | 5.984 | 1.816 / 46.62 | element 3 |
| 5 | 179.2635 | d5 | air |  |
| 6 | 200 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 300.6098 | 1.2 | 1.772499 / 49.61 | element 5 |
| 8 | 13.3131 | 6.828 | air |  |
| 9 | -69.6142 | 1 | 1.882997 / 40.76 | element 6 |
| 10 | 52.3687 | 1.331 | air |  |
| 11 | 34.6867 | 5.185 | 1.84666 / 23.78 | element 7 |
| 12 | -34.7377 | d12 | air |  |
| 13 | -38 | 1 | 1.816 / 46.62 | element 8, asphere |
| 14 | 57.9782 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 29.8741 | 3.478 | 1.541617 / 63.72 | element 9 |
| 17 | -32.8953 | 0.1 | air |  |
| 18 | 23.2358 | 3.97 | 1.49782 / 82.51 | element 10 |
| 19 | -24.0338 | 1 | 1.90366 / 31.27 | element 11 |
| 20 | -927.0383 | 4.133 | air |  |
| 21 | -59.0463 | 1 | 1.729157 / 54.66 | element 12, asphere |
| 22 | 13.2866 | 2.719 | 1.85026 / 32.35 | element 13 |
| 23 | 29.1334 | d23 | air |  |
| 24 | -248.1379 | 3.288 | 1.563839 / 60.68 | element 14 |
| 25 | -29.4441 | 0.1 | air |  |
| 26 | 49.5575 | 7.799 | 1.48749 / 70.4 | element 15 |
| 27 | -16.1456 | 1.301 | 1.90265 / 35.7 | element 16 |
| 28 | -34.4375 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 21.2541 | -3.64184E-06 | 8.39882E-09 | -3.74047E-11 | 7.81914E-14 |
| 13 | -2.9332 | 5.71903E-06 | 1.09072E-08 | 1.92007E-10 | 2.33529E-13 |
| 21 | -0.4236 | 5.28102E-06 | 3.16504E-08 | -2.35183E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70.5 | mm | 0.282 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 137.2 | mm | 0.549 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02 | mm | 0.15208 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.58 | mm | 0.29832 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.02 | mm | 0.32808 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.05 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
