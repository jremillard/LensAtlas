# Zoom lens, 17 elements, 12.36 to 97.97 mm, f/4.08

- lens: US10061106B2/example-18
- source: US10061106B2
- example: Example 18, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 97.97
- f_number: 4.08
- half_field_deg: 41.49 to 6.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 97.97 mm at f/4.08,
with a half field of 41.49 to 6.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.495 | 0.76 | 36.87 | 2.8 | 4.57 | 12.74 |
| 2 | 34.63 | 4.07 | 16.905 | 24.64 | 13.35 | 11.28 | 12.63 | 11.88 |
| 3 | 97.97 | 4.08 | 6.075 | 53.6 | 1.3 | 21.67 | 12.9 | 10.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.079 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.232 | 7.15 | 1.497 / 81.54 | element 2 |
| 3 | -3617.707 | 0.15 | air |  |
| 4 | 61.43 | 4.97 | 1.497 / 81.54 | element 3 |
| 5 | 170.088 | d5 | air |  |
| 6 | 258.176 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 14.511 | 7.55 | air | asphere |
| 8 | -21.242 | 1 | 1.43875 / 94.93 | element 5 |
| 9 | 37.222 | 3.8 | 1.92286 / 20.88 | element 6 |
| 10 | -89.968 | 1.65 | air |  |
| 11 | -23.138 | 1.2 | 1.883 / 40.76 | element 7 |
| 12 | -35.361 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 25.48 | 4.11 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -428.292 | 5.56 | air | asphere |
| 16 | 49.37 | 3.66 | 1.43875 / 94.93 | element 9 |
| 17 | -50.004 | 0.1 | air |  |
| 18 | 48.458 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 16.45 | 3.59 | 1.497 / 81.54 | element 11 |
| 20 | 50.864 | 1.1 | air |  |
| 21 | 25.537 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.931 | 4.94 | 1.58253 / 59.32 | element 13 |
| 23 | -72.348 | d23 | air | asphere |
| 24 | 97.559 | 0.9 | 1.83481 / 42.71 | element 14 |
| 25 | 11.406 | 3.1 | 1.8081 / 22.76 | element 15 |
| 26 | 17.138 | d26 | air |  |
| 27 | 30.229 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 21.727 | 9 | 1.51593 / 64.25 | element 17 |
| 29 | -35.062 | d29 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.59702E-06 | 4.07266E-08 | -3.08315E-11 | -4.5169E-14 | 0 |
| 7 | 0 | -2.16368E-05 | -1.80689E-08 | 2.53431E-10 | -2.20429E-12 | 3.51364E-14 |
| 14 | 0 | -7.9835E-06 | -2.95058E-08 | 4.84105E-11 | -6.176E-14 | 0 |
| 15 | 0 | 1.15167E-05 | -3.594306E-08 | 5.13666E-11 | 0 | 0 |
| 23 | 0 | 7.42561E-06 | 2.6348E-09 | -2.84963E-11 | 0 | 0 |
| 29 | 0 | 1.81113E-06 | -6.95321E-08 | 2.31304E-10 | -5.68376E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 97.97 | mm | 0.392 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
