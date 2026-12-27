# Zoom lens, 13 elements, 18.58 to 53.49 mm, f/3.56 to 5.87

- lens: US11513313B2/table-6
- source: US11513313B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.58 to 53.49
- f_number: 3.56 to 5.87
- half_field_deg: 36.32 to 14.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and camera system". It has 13
elements and 6 aspheric surfaces. The focal length is 18.58 to 53.49 mm at f/3.56 to 5.87, with a
half field of 36.32 to 14.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.58 | 3.56 | 36.32 | 32.96 | 3.15 | 2.34 | 3.38 | 9.42 | 34.95 |
| 2 | 36.51 | 4.68 | 20.51 | 8.5 | 3.89 | 1.6 | 9 | 3.79 | 50.7 |
| 3 | 53.49 | 5.87 | 14.32 | 1.28 | 4.29 | 1.2 | 12.35 | 0.44 | 66.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 1.6 | 1.7725 / 49.6 | element 1 |
| 2 | 18.85 | 4.5 | air |  |
| 3 | 26.555 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 22.754 | 4 | air | asphere |
| 5 | -586.4 | 1.25 | 1.6968 / 55.5 | element 3 |
| 6 | 21.473 | 0.5 | air |  |
| 7 | 21.403 | 4.5 | 1.8081 / 22 | element 4 |
| 8 | 43.781 | d8 | air |  |
| 9 | 113.037 | 2 | 1.5311 / 55.9 | element 5, asphere |
| 10 | -62.214 | d10 | air |  |
| 11 | -25.577 | 1 | 1.5311 / 55.9 | element 6 |
| 12 | 69.09 | d12 | air | asphere |
| 13 | 3436.015 | 2 | 1.5311 / 55.9 | element 7 |
| 14 | -32.138 | 0.15 | air | asphere |
| 15 | 24 | 4 | 1.60311 / 60.6 | element 8 |
| 16 | -23.373 | 0.75 | 1.84666 / 23.9 | element 9 |
| 17 | -53.85 | 1 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -775.077 | 0.6 | 1.58144 / 40.8 | element 10 |
| 20 | 13.12 | 2.1 | 1.8061 / 33.3 | element 11 |
| 21 | 23.477 | 1 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 1993.37 | 1.7 | 1.5311 / 55.9 | element 12 |
| 24 | 129.782 | 0.9 | air | asphere |
| 25 | 39.224 | 3.3 | 1.48749 / 70.2 | element 13 |
| 26 | -43.398 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.432691 | -2.01075E-05 | -5.77042E-08 | 2.18817E-10 | 7.74314E-14 |
| 4 | -0.880639 | -1.89233E-05 | -8.5752E-08 | 4.23972E-10 | -5.11033E-14 |
| 9 | 60.68 | -2.73271E-06 | -9.63836E-08 | 1.03681E-09 | 0 |
| 12 | 34.5986 | -1.7246E-06 | -2.2791E-07 | 2.66175E-09 | 0 |
| 14 | 6.16063 | 1.73713E-05 | 1.56379E-07 | -5.99782E-10 | 0 |
| 24 | -52.518 | 3.24345E-05 | 6.21489E-08 | -4.1927E-10 | 4.06004E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.58 | mm | 0.0743 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.95 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 36.51 | mm | 0.146 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.7 | mm | 0.203 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 53.49 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.45 | mm | 0.266 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
