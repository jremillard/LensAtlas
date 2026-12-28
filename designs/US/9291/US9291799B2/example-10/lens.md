# Zoom lens, 8 elements, 3.4 to 9.68 mm, f/2.37 to 4.66

- lens: US9291799B2/example-10
- source: US9291799B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 9.68
- f_number: 2.37 to 4.66
- half_field_deg: 35.57 to 12.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 8 elements and 7 aspheric surfaces. The focal
length is 3.4 to 9.68 mm at f/2.37 to 4.66, with a half field of 35.57 to 12.82 degrees. The table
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.4 | 2.37 | 35.57 | 6.71 | 1.52 | 1.87 |
| 2 | 5.73 | 3.41 | 21.32 | 3.89 | 1.1 | 5.11 |
| 3 | 9.68 | 4.66 | 12.825 | 0.75 | 1.82 | 7.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.014 | 0.5 | 1.72916 / 54.68 | element 1 |
| 2 | 3.612 | 1.08 | air |  |
| 3 | infinity | 4.6 | 1.883 / 40.8 |  |
| 4 | infinity | 0.18 | air |  |
| 5 | 116.222 | 0.61 | 2.10205 / 16.77 | element 2, asphere |
| 6 | -52.235 | d6 | air | asphere |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.202 | 1.54 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -18.78 | 0.05 | air | asphere |
| 10 | 3.681 | 1.57 | 1.497 / 81.54 | element 4 |
| 11 | -8.996 | 0.4 | 1.91082 / 35.25 | element 5 |
| 12 | 2.675 | 0.26 | air |  |
| 13 | 3.864 | 1.49 | 1.53367 / 55.82 | element 6 |
| 14 | -5.133 | d14 | air | asphere |
| 15 | -14.626 | 0.4 | 1.53367 / 55.82 | element 7 |
| 16 | 4.801 | d16 | air |  |
| 17 | -7.442 | 1 | 1.63493 / 23.9 | element 8, asphere |
| 18 | -2.252 | 0.05 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -10 | -1.6022E-04 | 3.31764E-05 |
| 6 | 0 | -6.22842E-04 | 2.77701E-05 |
| 8 | -1.41 | 1.70738E-03 | 5.38227E-05 |
| 9 | 5 | 7.57941E-04 | 7.50268E-06 |
| 14 | 3.458 | 6.59706E-03 | -6.281E-06 |
| 17 | 0 | 4.69856E-03 | 6.69429E-04 |
| 18 | -5 | -2.41366E-03 | 1.03144E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 5.73 | mm | 0.0229 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 9.68 | mm | 0.0387 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
