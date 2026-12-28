# Zoom lens, 11 elements, 4.49 to 103.77 mm, f/2.89 to 7.02

- lens: US9158099B2/example-5
- source: US9158099B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 103.77
- f_number: 2.89 to 7.02
- half_field_deg: 45.16 to 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.49 to 103.77 mm at f/2.89
to 7.02, with a half field of 45.16 to 2.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 2.89 | 45.16 | 0.31 | 18.5 | 2.11 | 2.61 | 7.69 |
| 2 | 21.05 | 5 | 10.1 | 10.56 | 6.71 | 12.44 | 5.76 | 3.96 |
| 3 | 103.77 | 7.02 | 2.12 | 20.81 | 0.54 | 15.55 | 10.55 | 0.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.783 | 0.9 | 1.63493 / 23.9 | element 1 |
| 2 | 16.925 | 0.9 | air |  |
| 3 | 28 | 1.8 | 1.5311 / 55.91 | element 2 |
| 4 | 84.566 | 0.15 | air |  |
| 5 | 15.407 | 2.5 | 1.497 / 81.54 | element 3 |
| 6 | 338.274 | d6 | air |  |
| 7 | 12168.97 | 0.3 | 1.83481 / 42.71 | element 4 |
| 8 | 5.368 | 2.6 | air |  |
| 9 | -11.502 | 0.4 | 1.74156 / 49.21 | element 5, asphere |
| 10 | 20.854 | 0.1 | air | asphere |
| 11 | 12.658 | 1.25 | 1.94595 / 17.98 | element 6 |
| 12 | -178.364 | d12 | air |  |
| 13 | infinity | 0.66 | air | stop |
| 14 | 6.126 | 1.87 | 1.58313 / 59.38 | element 7, asphere |
| 15 | -25.571 | 1.3 | air | asphere |
| 16 | 37.078 | 0.4 | 1.91082 / 35.25 | element 8 |
| 17 | 4.697 | 2.31 | 1.48749 / 70.23 | element 9 |
| 18 | -12.414 | d18 | air |  |
| 19 | -18.971 | 0.5 | 1.5311 / 55.91 | element 10 |
| 20 | 17.585 | d20 | air |  |
| 21 | 157.227 | 1.9 | 1.5311 / 55.91 | element 11, asphere |
| 22 | -9 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 7.14419E-04 | -9.92786E-06 | -9.58646E-08 | 0 |
| 10 | 0 | 6.15831E-04 | -1.93202E-05 | 0 | 0 |
| 14 | 0 | -3.75974E-04 | 8.77096E-07 | -5.3336E-07 | -1.13725E-08 |
| 15 | 0 | 3.00622E-04 | 5.43055E-07 | -5.32866E-07 | 0 |
| 21 | 0 | -5.97082E-04 | 0 | 0 | 0 |
| 22 | 0 | -2.46536E-04 | 3.88957E-06 | -9.51803E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 21.05 | mm | 0.0842 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 103.77 | mm | 0.415 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
