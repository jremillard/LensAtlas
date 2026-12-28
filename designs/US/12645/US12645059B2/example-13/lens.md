# Zoom lens, 13 elements, 16.486 to 34.373 mm, f/4.1

- lens: US12645059B2/example-13
- source: US12645059B2
- example: Example 13, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.486 to 34.373
- f_number: 4.1
- half_field_deg: 56.4 to 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 16.486 to 34.373
mm at f/4.1, with a half field of 56.4 to 30.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.486 | 4.1 | 56.4 | 21.587 | 2.258 | 0.072 | 10.034 |
| 2 | 24.351 | 4.1 | 41.5 | 9.307 | 3.092 | 0.862 | 16.953 |
| 3 | 34.373 | 4.1 | 30.8 | 0.266 | 4.714 | 2.185 | 22.455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.314 | 0.957 | 1.81786 / 47.23 | element 1 |
| 2 | 18.61214 | 4.164 | air |  |
| 3 | 44.78912 | 1.77 | 1.99999 / 19.38 | element 2, asphere |
| 4 | 19.23066 | 9.492 | air | asphere |
| 5 | -37.62991 | 1.038 | 1.51673 / 62.74 | element 3 |
| 6 | 66.29311 | 3 | 2.00272 / 19.32 | element 4 |
| 7 | -124.99412 | d7 | air |  |
| 8 | 26.35896 | 2.241 | 1.84924 / 39.24 | element 5 |
| 9 | 109.39276 | 12.38 | air |  |
| 10 | 31.17424 | 4.19 | 1.64075 / 60.62 | element 6 |
| 11 | -17.57407 | 0.8 | 1.9189 / 31.14 | element 7 |
| 12 | -32.69369 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -71.56806 | 2 | 1.93128 / 26.99 | element 8, asphere |
| 15 | 51.05506 | 0.632 | air | asphere |
| 16 | 30.26086 | 4.666 | 1.59201 / 67.02 | element 9, asphere |
| 17 | -15.85655 | d17 | air | asphere |
| 18 | -25.8176 | 0.9 | 1.95272 / 31.31 | element 10 |
| 19 | 25.20563 | 0.446 | air |  |
| 20 | 25.20563 | 5 | 1.71736 / 29.5 | element 11 |
| 21 | -31.06412 | 0.031 | air |  |
| 22 | 78.25534 | 1 | 1.80633 / 48.41 | element 12 |
| 23 | 20.22523 | d23 | air |  |
| 24 | -790.88944 | 1.833 | 1.98613 / 16.48 | element 13 |
| 25 | -124.99538 | 13.766 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.4905681 | 8.0928661E-05 | -3.8322221E-07 | 1.2035826E-09 | -1.9722083E-12 | 1.0994088E-15 | 0 | 0 |
| 4 | -0.8056622 | 9.9895248E-05 | -2.3640572E-07 | -5.7736106E-10 | 8.2568096E-12 | -2.04161E-14 | 0 | 0 |
| 14 | 0 | -1.0867392E-04 | 6.5886311E-07 | -1.3728318E-08 | 1.1510409E-10 | -1.2102219E-12 | 0 | 0 |
| 15 | 0 | -5.1104925E-05 | 7.4247331E-07 | -6.6587598E-09 | 6.2154176E-12 | -6.2120862E-13 | 0 | 0 |
| 16 | 0 | -5.7894315E-06 | -1.3344483E-07 | 2.6516087E-09 | -1.6747864E-11 | 3.6469622E-14 | 4.4080159E-16 | 3.3285194E-18 |
| 17 | 0 | 9.4066802E-06 | -1.1796667E-07 | -3.6872037E-09 | 8.022516E-11 | 1.623165E-13 | -6.9553217E-15 | 6.9693881E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.486 | mm | 0.0659 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.766 | mm | 0.0551 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 24.351 | mm | 0.0974 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.766 | mm | 0.0551 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 34.373 | mm | 0.137 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.766 | mm | 0.0551 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
