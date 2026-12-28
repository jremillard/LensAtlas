# Zoom lens, 12 elements, 4.61 to 44.25 mm, f/3.97 to 7

- lens: US8526116B2/example-10
- source: US8526116B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 44.25
- f_number: 3.97 to 7
- half_field_deg: 40.66 to 5.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 12 elements and 8 aspheric surfaces. The focal length is
4.61 to 44.25 mm at f/3.97 to 7, with a half field of 40.66 to 5.17 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 3.97 | 40.66 | 0.5 | 10.62 | 9.01 | 7.1 | 2.22 |
| 2 | 18.32 | 5.64 | 11.78 | 7 | 4.12 | 4.24 | 6.8 | 7.3 |
| 3 | 44.25 | 7 | 5.17 | 10.12 | 1 | 1.4 | 1.9 | 15.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.57 | 0.62 | 1.902 / 25.1 | element 1 |
| 2 | 12.038 | 2.73 | air | asphere |
| 3 | infinity | 11.97 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 21.938 | 3.25 | 1.497 / 81.54 | element 2, asphere |
| 6 | -13.773 | 0.2 | air | asphere |
| 7 | 29.7 | 2.07 | 1.69575 / 56.39 | element 3 |
| 8 | -49.852 | d8 | air |  |
| 9 | -17.356 | 0.4 | 1.76802 / 49.24 | element 4, asphere |
| 10 | 6.262 | 1.3 | air | asphere |
| 11 | -16.296 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 14.721 | 1.72 | 1.94595 / 17.98 | element 6 |
| 13 | -30.504 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 7.086 | 1.45 | 1.58313 / 59.38 | element 7, asphere |
| 16 | 12.916 | d16 | air |  |
| 17 | 7.273 | 2.92 | 1.497 / 81.54 | element 8 |
| 18 | -34.798 | 0.5 | 1.90366 / 31.32 | element 9 |
| 19 | 11.203 | 0.2 | air |  |
| 20 | 10.919 | 2.18 | 1.525 / 55.8 | element 10, asphere |
| 21 | -9.055 | d21 | air | asphere |
| 22 | 14.809 | 1.1 | 1.89991 / 30.66 | element 11 |
| 23 | 5.293 | d23 | air |  |
| 24 | 29.036 | 2.6 | 1.52542 / 55.78 | element 12 |
| 25 | -10.758 | 0.15 | air |  |
| 26 | infinity | 0.42 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -4.467 | 3.91245E-04 | -2.16192E-06 | 3.03393E-08 |
| 5 | -3 | -1.84363E-05 | -5.9206E-07 | 4.11059E-09 |
| 6 | -0.046 | 3.03309E-05 | -5.52836E-07 | 1.91955E-09 |
| 9 | 0 | 1.42686E-04 | 0 | 0 |
| 10 | 0 | -6.35859E-04 | -6.24495E-06 | 0 |
| 15 | 0 | -3.09946E-04 | -5.0302E-06 | 0 |
| 20 | 0 | -7.60026E-04 | 0 | 0 |
| 21 | 0 | 2.41202E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 18.32 | mm | 0.0733 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 44.25 | mm | 0.177 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
