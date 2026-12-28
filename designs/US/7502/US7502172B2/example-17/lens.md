# Zoom lens, 7 elements, 6.52 to 25.07 mm, f/3.04 to 7.09

- lens: US7502172B2/example-17
- source: US7502172B2
- example: Example 17, TABLE-US-00049 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.52 to 25.07
- f_number: 3.04 to 7.09
- half_field_deg: 30.15 to 7.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.52 to 25.07 mm at
f/3.04 to 7.09, with a half field of 30.15 to 7.97 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.52 | 3.04 | 30.15 | 16.37 | 2.29 | 2.8 |
| 2 | 12.55 | 4.5 | 15.55 | 7.85 | 8.5 | 1.76 |
| 3 | 25.07 | 7.09 | 7.975 | 1.56 | 18.07 | 2.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.181 | 0.92 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 21.906 | d2 | air | asphere |
| 3 | 6.268 | 1.63 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -9.628 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -9.628 | 1.28 | 1.48749 / 70.23 | element 4 |
| 6 | -36.586 | 0.1 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 15.142 | 1.59 | 1.92286 / 18.9 | element 5 |
| 9 | 4.115 | d9 | air |  |
| 10 | -57.058 | 2.63 | 1.6935 / 53.21 | element 6 |
| 11 | -7.792 | d11 | air | asphere |
| 12 | -133.522 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | 154.287 | 0.16 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -12.994 | -1.6233E-04 | -5.98347E-06 | 3.89382E-07 | -3.89826E-09 |
| 2 | -1.612 | -1.80218E-05 | -1.19773E-05 | 4.95776E-07 | 2.1034E-11 |
| 3 | -0.289 | -6.38433E-04 | -2.17034E-05 | 4.50188E-07 | 0 |
| 11 | -4.538 | -6.52811E-04 | 9.29476E-06 | 2.09845E-07 | -9.20293E-09 |
| 12 | 1032.803 | -1.37679E-03 | 6.16885E-05 | -4.02989E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.52 | mm | 0.0261 | printed | TABLE-US-00049 or the text next to it |
| f_2 | focal length | position 2 | 12.55 | mm | 0.0502 | printed | TABLE-US-00049 or the text next to it |
| f_3 | focal length | position 3 | 25.07 | mm | 0.1 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
