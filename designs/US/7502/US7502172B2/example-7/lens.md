# Zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6

- lens: US7502172B2/example-7
- source: US7502172B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 18.6
- f_number: 3.3 to 6
- half_field_deg: 32.03 to 11.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.5 to 18.6 mm at
f/3.3 to 6, with a half field of 32.03 to 11.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.3 | 32.035 | 13.21 | 2.66 | 2.38 |
| 2 | 10.7 | 4.3 | 19.1 | 7.02 | 6.58 | 1.85 |
| 3 | 18.6 | 6 | 11.32 | 1.98 | 12.06 | 2.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.12 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 21.36 | d2 | air | asphere |
| 3 | 5.06 | 1.34 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -28.73 | 0.1 | air |  |
| 5 | infinity | 0.21 | air | stop |
| 6 | 9.71 | 1.33 | 1.8044 / 39.59 | element 3 |
| 7 | -9.9 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -9.9 | 0.6 | 1.80518 / 25.42 | element 5 |
| 9 | 3.06 | d9 | air |  |
| 10 | -61.52 | 2.35 | 1.52542 / 55.78 | element 6 |
| 11 | -6.61 | d11 | air | asphere |
| 12 | -11.51 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -8.59 | 0.13 | air |  |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.7516 | 1.2358E-05 | 1.6437E-05 | -2.308E-07 | -6.527E-10 |
| 2 | 4.2647 | -2.3091E-04 | 9.5848E-06 | 7.535E-07 | -2.5412E-08 |
| 3 | -1.8544 | 7.5794E-04 | -3.3738E-05 | 0 | 0 |
| 11 | -0.9391 | -8.6045E-05 | 1.9294E-06 | -1.2024E-06 | 4.1048E-08 |
| 12 | 0 | -1.9309E-03 | 3.2847E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
