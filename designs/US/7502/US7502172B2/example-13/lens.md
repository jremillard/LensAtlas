# Zoom lens, 6 elements, 6.58 to 31.16 mm, f/2.92 to 8

- lens: US7502172B2/example-13
- source: US7502172B2
- example: Example 13, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.58 to 31.16
- f_number: 2.92 to 8
- half_field_deg: 29.78 to 6.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 7 aspheric surfaces. The focal length is 6.58 to 31.16 mm at
f/2.92 to 8, with a half field of 29.78 to 6.37 degrees. The table gives 3 positions.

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
| 1 | 6.58 | 2.92 | 29.78 | 18.81 | 2.44 | 2.88 |
| 2 | 13.77 | 4.6 | 14.14 | 7.94 | 8.75 | 2.13 |
| 3 | 31.16 | 8 | 6.365 | 1.22 | 21.19 | 2.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.55 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 7436.537 | d2 | air | asphere |
| 3 | 6.077 | 1.52 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -150.366 | 0.1 | air | asphere |
| 5 | 6.526 | 1.36 | 1.48749 / 70.23 | element 3 |
| 6 | 37.335 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 24.486 | 1.12 | 1.84666 / 23.78 | element 4 |
| 9 | 3.563 | d9 | air |  |
| 10 | -23.541 | 2.36 | 1.52542 / 55.78 | element 5 |
| 11 | -5.492 | d11 | air | asphere |
| 12 | -7.93 | 1 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -12.641 | 0.13 | air | asphere |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.252 | 4.46874E-04 | -3.21208E-06 | -1.25897E-08 | 1.39474E-10 |
| 2 | -473170157.333 | 7.68713E-04 | -4.88083E-06 | 1.15119E-07 | -2.11027E-09 |
| 3 | -0.321 | 1.92387E-04 | -1.64944E-05 | 8.18573E-06 | 0 |
| 4 | -17580.141 | 2.40113E-04 | 5.33829E-05 | 5.75258E-06 | 0 |
| 11 | -3.213 | -8.34348E-04 | 1.29221E-05 | -5.0065E-07 | 8.93581E-09 |
| 12 | -22.737 | -2.69634E-03 | 9.8973E-05 | 8.97548E-07 | -3.19078E-07 |
| 13 | -160.409 | -1.91887E-03 | 6.30689E-05 | 3.1846E-06 | -3.24049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.58 | mm | 0.0263 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 13.77 | mm | 0.0551 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 31.16 | mm | 0.125 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
