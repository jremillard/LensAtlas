# Wide-angle lens, 18 elements, 6.12 mm, f/2.88

- lens: US9958656B2/example-20
- source: US9958656B2
- example: Example 20, TABLE-US-00020 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.88
- half_field_deg: 61.22
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 18 elements and 7 aspheric surfaces. The focal length is 6.12 mm at f/2.88, with a
half field of 61.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.379 | 2.5 | 1.73 / 51.37 | element 1 |
| 2 | 26 | 4.95 | air |  |
| 3 | 21.383 | 2.8 | 1.497 / 81.61 | element 2, asphere |
| 4 | 7.778 | 11.67 | air | asphere |
| 5 | 16.453 | 1.5 | 1.497 / 81.61 | element 3, asphere |
| 6 | 11.672 | 5.94 | air | asphere |
| 7 | -651.99 | 1.15 | 1.497 / 81.61 | element 4 |
| 8 | 17.319 | 3.38 | air |  |
| 9 | 19.538 | 2.48 | 1.91082 / 35.25 | element 5 |
| 10 | 30.349 | 14.83 | air |  |
| 11 | 46.648 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 15.189 | 3.83 | 1.65412 / 39.68 | element 7 |
| 13 | -34.871 | 5.88 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | -582.288 | 2.07 | 1.51742 / 52.43 | element 8 |
| 16 | -18.513 | 0.1 | air |  |
| 17 | -28.291 | 0.7 | 1.91082 / 35.25 | element 9 |
| 18 | 61.296 | 0.1 | air |  |
| 19 | 21.509 | 2.5 | 1.8081 / 22.76 | element 10 |
| 20 | -68.495 | 0.33 | air |  |
| 21 | -34.588 | 0.74 | 1.91082 / 35.25 | element 11 |
| 22 | 35.798 | 5.94 | air |  |
| 23 | 14.272 | 3.85 | 1.497 / 81.54 | element 12, asphere |
| 24 | -74.069 | 0.1 | air | asphere |
| 25 | 34.532 | 0.7 | 1.883 / 40.76 | element 13 |
| 26 | 11.398 | 3.66 | 1.497 / 81.61 | element 14 |
| 27 | 279.489 | 0.19 | air |  |
| 28 | 24.986 | 5.08 | 1.497 / 81.61 | element 15 |
| 29 | -14.208 | 0.1 | air |  |
| 30 | -24.581 | 0.7 | 1.51633 / 64.14 | element 16 |
| 31 | 11.928 | 7 | 1.497 / 81.54 | element 17 |
| 32 | -13.997 | 0.3 | air |  |
| 33 | -14.78 | 1.33 | 1.6935 / 53.28 | element 18 |
| 34 | -198.144 | 14.66 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.65 | -2.80409E-05 | -3.07351E-08 | 2.93806E-10 | -5.58279E-13 | 4.4693E-16 |
| 4 | -0.917 | 1.72731E-05 | -2.75487E-07 | -1.419E-09 | 4.76038E-12 | 5.37084E-15 |
| 5 | -1.754 | -1.77069E-04 | 3.04854E-07 | 2.39607E-09 | -1.03995E-11 | 1.23846E-14 |
| 6 | -5.053 | 1.15629E-04 | -2.98533E-06 | 4.33574E-08 | -2.72864E-10 | 7.78197E-13 |
| 23 | 0 | -3.36547E-05 | 5.89797E-07 | -1.10876E-09 | 8.89272E-11 | 0 |
| 24 | 0 | 6.05585E-05 | 1.1031E-06 | -2.14934E-09 | 1.61473E-10 | 0 |
| 34 | 0 | 8.67321E-05 | 1.9069E-07 | -1.63483E-09 | 6.73794E-11 | -4.6122E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.22 deg | 10.19 | mm | 0.204 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
