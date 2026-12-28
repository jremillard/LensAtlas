# Zoom lens, 19 elements, 16.4 to 34 mm, f/2.8 to 2.85

- lens: US10606047B2/example-5
- source: US10606047B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.8 to 2.85
- half_field_deg: 53.3 to 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 19 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.8 to 2.85, with a half field of
53.3 to 29.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d25 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.8 | 53.3 | 27.207 | 3 | 11.15 | 23.319 |
| 2 | 23.5 | 2.84 | 40 | 12.364 | 11.348 | 6.221 | 30.4 |
| 3 | 34 | 2.85 | 29.8 | 2 | 16.997 | 1.2 | 43.801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.03011 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 11.176 | air | asphere |
| 3 | -149.10992 | 1.788 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 166.28713 | 1.9 | air |  |
| 5 | -178.76254 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 70.87126 | 1.2 | air |  |
| 7 | 54.15316 | 5.068 | 1.7552 / 27.6 | element 4 |
| 8 | -156.77207 | d8 | air |  |
| 9 | 65.37596 | 4.042 | 1.57957 / 53.7 | element 5 |
| 10 | -86.40087 | 0.1 | air |  |
| 11 | 32.87197 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 18.04495 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 43.87059 | 6.261 | air |  |
| 14 | 54.51621 | 4.209 | 1.62299 / 58.1 | element 8 |
| 15 | -64.87306 | 0.1 | air |  |
| 16 | -89.1899 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 358.37492 | d17 | air |  |
| 18 | infinity | 3.263 | air | stop |
| 19 | -36.39076 | 1 | 1.804 / 46.6 | element 10 |
| 20 | 437.40063 | 0.1 | air |  |
| 21 | 79.71445 | 3.263 | 1.84666 / 23.8 | element 11 |
| 22 | -81.04803 | 2 | air |  |
| 23 | -98.92231 | 1 | 1.804 / 46.6 | element 12 |
| 24 | 45.071 | 2.162 | 1.80518 / 25.4 | element 13 |
| 25 | 97.54115 | d25 | air | asphere |
| 26 | 27.56072 | 9.635 | 1.497 / 81.7 | element 14 |
| 27 | -31.58623 | 1.5 | 1.902 / 25.3 | element 15 |
| 28 | -39.39114 | 0.1 | air |  |
| 29 | 38.11576 | 1.5 | 1.90366 / 31.3 | element 16 |
| 30 | 37.86683 | 10.551 | 1.48749 / 70.3 | element 17 |
| 31 | -23.33658 | 1.5 | 1.95 / 29.4 | element 18 |
| 32 | -64.06913 | 1.309 | air |  |
| 33 | -35.25758 | 2 | 1.80604 / 40.7 | element 19 |
| 34 | -66.66667 | d34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.89628E-06 | 4.72674E-09 | -4.61029E-12 | 5.3073E-15 |
| 2 | -1 | -9.24789E-07 | -4.40603E-09 | 4.08078E-11 | -1.12994E-13 |
| 3 | 0 | -2.38367E-06 | -3.53563E-09 | 1.63815E-11 | -1.35114E-13 |
| 25 | 0 | -1.99178E-06 | -6.94424E-09 | 4.45213E-11 | -8.23905E-14 |
| 34 | 0 | 1.62225E-05 | 1.55144E-08 | -2.37565E-11 | 6.72404E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.319 | mm | 0.0933 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.3 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.4 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.801 | mm | 0.175 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
