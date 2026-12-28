# Zoom lens, 17 elements, 12.35 to 98.01 mm, f/4.05 to 4.06

- lens: US10061106B2/example-6
- source: US10061106B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.35 to 98.01
- f_number: 4.05 to 4.06
- half_field_deg: 41.2 to 6.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.35 to 98.01 mm at f/4.05
to 4.06, with a half field of 41.2 to 6.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.35 | 4.05 | 41.2 | 0.6 | 35.4 | 2.54 | 4.98 |
| 2 | 34.62 | 4.07 | 17.06 | 16.72 | 9.82 | 13.52 | 11.77 |
| 3 | 98.01 | 4.06 | 6.105 | 52.69 | 1.3 | 19.51 | 13.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.525 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 68.074 | 7.55 | 1.497 / 81.54 | element 2 |
| 3 | -767.529 | 0.15 | air |  |
| 4 | 62.581 | 4.78 | 1.497 / 81.54 | element 3 |
| 5 | 174.408 | d5 | air |  |
| 6 | 243.654 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 14.287 | 7.55 | air | asphere |
| 8 | -19.803 | 1.2 | 1.618 / 63.4 | element 5 |
| 9 | 38.059 | 4.59 | 2.00069 / 25.46 | element 6 |
| 10 | -34.196 | 1.4 | air |  |
| 11 | -19.169 | 1.3 | 1.883 / 40.76 | element 7 |
| 12 | -34.403 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 21.814 | 5.18 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -91.531 | 3.12 | air | asphere |
| 16 | 290 | 3.04 | 1.497 / 81.54 | element 9 |
| 17 | -36.113 | 0.4 | air |  |
| 18 | 116.284 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 16.738 | 3.29 | 1.497 / 81.54 | element 11 |
| 20 | 45.083 | 1.2 | air |  |
| 21 | 24.279 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.124 | 5.44 | 1.58313 / 59.38 | element 13 |
| 23 | -49.287 | d23 | air | asphere |
| 24 | 102.058 | 2.91 | 1.80809 / 22.76 | element 14 |
| 25 | -24.502 | 0.9 | 1.8061 / 40.92 | element 15 |
| 26 | 17.396 | d26 | air |  |
| 27 | 30 | 9.31 | 1.497 / 81.54 | element 16, asphere |
| 28 | -22.231 | 1.3 | 2.001 / 29.13 | element 17 |
| 29 | -33.019 | 11.87 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.88239E-05 | 3.02782E-07 | -1.26448E-09 | 2.0703E-12 |
| 7 | 0 | -4.82209E-05 | 1.4415E-07 | 2.12599E-09 | -1.43449E-11 |
| 14 | 0 | -1.44228E-05 | -1.81726E-08 | 4.98079E-11 | 0 |
| 15 | 0 | 1.95511E-05 | -3.48201E-08 | 1.12912E-10 | 0 |
| 23 | 0 | 7.9646E-06 | 1.93548E-08 | -3.83185E-11 | 0 |
| 27 | 0 | 1E-06 | 4.26086E-08 | -9.41927E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.35 | mm | 0.0494 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.62 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
