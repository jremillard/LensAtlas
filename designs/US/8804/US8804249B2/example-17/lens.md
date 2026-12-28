# Zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.62 to 2.89

- lens: US8804249B2/example-17
- source: US8804249B2
- example: Example 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 1.62 to 2.89
- half_field_deg: 38.14 to 8.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 5.06 to 24.29 mm at f/1.62 to
2.89, with a half field of 38.14 to 8.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 1.62 | 38.14 | 0.3 | 20.74 | 1.2 | 2 | 4.23 |
| 2 | 11.08 | 2.09 | 19.555 | 6.8 | 7 | 1.7 | 2.49 | 7.28 |
| 3 | 24.29 | 2.89 | 8.895 | 15.76 | 1.53 | 7.91 | 5.36 | 2.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.141 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 20 | 3.14 | 1.72916 / 54.68 | element 2 |
| 3 | 191.094 | d3 | air |  |
| 4 | 79.229 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 7.818 | 4.72 | air |  |
| 6 | -21.697 | 0.6 | 1.883 / 40.76 | element 4 |
| 7 | 62.56 | 0.2 | air |  |
| 8 | 22.812 | 1.58 | 1.92286 / 18.9 | element 5 |
| 9 | -99.983 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.463 | 2.59 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -55.738 | 0.1 | air | asphere |
| 13 | 14.654 | 1.3 | 2.00069 / 25.46 | element 7 |
| 14 | 64.279 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 5.962 | 1.51 | air |  |
| 16 | -148.603 | 0.4 | 1.68893 / 31.07 | element 9 |
| 17 | 5.349 | 2.7 | 1.618 / 63.4 | element 10 |
| 18 | -11.901 | d18 | air | asphere |
| 19 | -39.047 | 0.4 | 1.497 / 81.54 | element 11 |
| 20 | 24.202 | d20 | air | asphere |
| 21 | 15.551 | 1.7 | 1.58313 / 59.38 | element 12, asphere |
| 22 | -151.761 | d22 | air |  |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.72419E-04 | 7.44613E-07 | -1.93173E-08 | 0 |
| 12 | 0 | 1.99335E-04 | 4.9553E-07 | -9.19351E-09 | 0 |
| 18 | 0 | -7.90096E-05 | 7.42629E-07 | -8.75389E-08 | 0 |
| 20 | 0 | 2.84071E-05 | 5.68977E-06 | -4.57314E-07 | 0 |
| 21 | 0 | -1.66922E-06 | 2.92808E-06 | -8.46943E-08 | -4.15537E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 11.08 | mm | 0.0443 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
