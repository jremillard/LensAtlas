# Zoom lens, 11 elements, 6.07 to 18.77 mm, f/1.85 to 2.37

- lens: US8325423B2/example-10
- source: US8325423B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.07 to 18.77
- f_number: 1.85 to 2.37
- half_field_deg: 38.97 to 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.07 to 18.77 mm at
f/1.85 to 2.37, with a half field of 38.97 to 29.7 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.07 | 1.85 | 38.965 | 0.3 | 21.11 | 3.12 | 5.19 |
| 2 | 12.74 | 2.18 | 19.875 | 7.65 | 6.47 | 6.34 | 6.79 |
| 3 | 23.52 | 2.53 | 10.905 | 15.93 | 1.1 | 11.96 | 6.04 |
| 4 | 8.23 | 1.98 | 29.695 | 3.02 | 13.93 | 4.32 | 5.78 |
| 5 | 18.77 | 2.37 | 13.665 | 13 | 2.52 | 9.12 | 6.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.866 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.559 | 3.71 | 1.816 / 46.62 | element 2 |
| 3 | 174.804 | d3 | air |  |
| 4 | 60.047 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.506 | 5.02 | air |  |
| 6 | -37.235 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 14.856 | 1.33 | air | asphere |
| 8 | 23.081 | 2.1 | 2.00069 / 25.46 | element 5 |
| 9 | -193.679 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 12.728 | 2.1 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -166.062 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 8.533 | 2.26 | 1.64 / 60.08 | element 7 |
| 15 | 18.398 | 0.7 | 1.72825 / 28.46 | element 8 |
| 16 | 6.251 | 2.21 | air |  |
| 17 | -39.806 | 0.7 | 1.68893 / 31.07 | element 9 |
| 18 | 14.82 | 2.58 | 1.497 / 81.54 | element 10 |
| 19 | -10.625 | d19 | air | asphere |
| 20 | 11.681 | 2.5 | 1.497 / 81.61 | element 11, asphere |
| 21 | 65.043 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.39775E-05 | -5.89083E-07 | -3.00001E-09 | -4.86913E-11 |
| 7 | 0 | -9.60358E-05 | -8.97426E-07 | -1.12664E-08 | 9.31137E-11 |
| 11 | 0 | 5.78306E-07 | -2.26619E-07 | -3.05673E-09 | 0 |
| 12 | 0 | 1.0374E-04 | -2.68617E-07 | 0 | 0 |
| 19 | 0 | 1.30548E-05 | -2.48736E-08 | -5.88997E-08 | 0 |
| 20 | 0 | -3.17374E-05 | -8.92951E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.74 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.52 | mm | 0.0941 | printed | TABLE-US-00010 or the text next to it |
| f_4 | focal length | position 4 | 8.23 | mm | 0.0329 | printed | TABLE-US-00010 or the text next to it |
| f_5 | focal length | position 5 | 18.77 | mm | 0.0751 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Field: half of the printed full angles. The table prints 7.33 for the last one, which must be
  27.33, close to the 27.65 of the example before.
