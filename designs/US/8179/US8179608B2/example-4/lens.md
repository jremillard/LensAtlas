# Zoom lens, 13 elements, 6.25 to 60.12 mm, f/3.1 to 5.19

- lens: US8179608B2/example-4
- source: US8179608B2
- example: Numerical Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 60.12
- f_number: 3.1 to 5.19
- half_field_deg: 31.8 to 3.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 6.25 to 60.12
mm at f/3.1 to 5.19, with a half field of 31.8 to 3.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.25 | 3.1 | 31.8 | 0.7 | 4.69 | 16.34 | 7.2 | 5.32 |
| 2 | 15.15 | 4.09 | 14.35 | 5.13 | 2.33 | 5.11 | 13.22 | 10.52 |
| 3 | 60.12 | 5.19 | 3.69 | 15.46 | 0.82 | 0.5 | 24.31 | 4.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.164 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 22.5 | 3.63 | 1.59201 / 67 | element 2 |
| 3 | 294.86 | 0.08 | air |  |
| 4 | 23.789 | 3.09 | 1.7725 / 49.6 | element 3 |
| 5 | 116.383 | d5 | air |  |
| 6 | 476.092 | 1 | 1.84862 / 40 | element 4 |
| 7 | 7.55 | 2.99 | air | asphere |
| 8 | -16.254 | 0.75 | 1.7725 / 49.6 | element 5 |
| 9 | 21.781 | 0.08 | air |  |
| 10 | 14.677 | 1.55 | 1.94595 / 18 | element 6 |
| 11 | 510.339 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | -42.265 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -85.761 | d15 | air |  |
| 16 | 7.228 | 2.55 | 1.58913 / 61.1 | element 8, asphere |
| 17 | -50.715 | 0.14 | air |  |
| 18 | 78.471 | 0.55 | 1.8061 / 33.3 | element 9 |
| 19 | 10.061 | 1.78 | air |  |
| 20 | infinity | 3.18 | air | stop |
| 21 | 11.789 | 2.51 | 1.497002 / 81.6 | element 10, asphere |
| 22 | -39.467 | 4.54 | air |  |
| 23 | -7.255 | 0.55 | 1.7432 / 49.3 | element 11 |
| 24 | -10.395 | d24 | air |  |
| 25 | 18.795 | 2.45 | 1.6935 / 53.2 | element 12, asphere |
| 26 | -41.1 | 0.55 | 1.84666 / 23.9 | element 13 |
| 27 | 453.607 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.19677 | -2.31685E-05 | 3.97075E-07 | -1.83993E-08 | 7.05119E-10 |
| 16 | -0.445643 | -6.13487E-05 | -1.09451E-06 | 2.78333E-09 | 0 |
| 21 | -0.570223 | -6.90837E-05 | 2.19332E-06 | -1.30202E-07 | 3.74301E-09 |
| 25 | 0.43493 | 3.63367E-07 | -2.58112E-07 | 8.93125E-09 | -5.95764E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.32 | mm | 0.0213 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.52 | mm | 0.0421 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 60.12 | mm | 0.24 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.05 | mm | 0.0301 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
