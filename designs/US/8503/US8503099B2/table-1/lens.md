# Zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.25 to 4.44

- lens: US8503099B2/table-1
- source: US8503099B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.35
- f_number: 3.25 to 4.44
- half_field_deg: 31.73 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.49 to 18.35 mm at f/3.25 to
4.44, with a half field of 31.73 to 11.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 3.25 | 31.73 | 1.3662 | 7.3857 | 5.4454 | 6.1696 | 0.579626 |
| 2 | 13 | 3.92 | 15.84 | 5.9198 | 2.8321 | 2.6465 | 8.9684 | 0.575451 |
| 3 | 18.35 | 4.44 | 11.26 | 7.7019 | 1.05 | 1.1 | 10.515 | 0.573606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 10.8266 | 2.76 | air |  |
| 3 | infinity | 10.5 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.6854 | 2.54 | 1.77377 / 47.18 | element 2, asphere |
| 6 | -24.9579 | d6 | air |  |
| 7 | 49.4226 | 1 | 1.8061 / 40.88 | element 3 |
| 8 | 10.1943 | 1.32 | air | asphere |
| 9 | -11.0741 | 0.7 | 1.7725 / 49.6 | element 4 |
| 10 | 8.9104 | 1.4 | 1.92286 / 18.9 | element 5 |
| 11 | 66.6471 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 8.0543 | 1.33 | 1.6935 / 53.2 | element 6, asphere |
| 14 | -23.6288 | 0.1 | air |  |
| 15 | 14.5229 | 1.55 | 1.6516 / 58.55 | element 7 |
| 16 | -5.8631 | 0.7 | 1.83481 / 42.71 | element 8 |
| 17 | 8.2446 | d17 | air |  |
| 18 | 9.6258 | 2.04 | 1.58913 / 61.16 | element 9 |
| 19 | -11.5184 | 0.1 | air | asphere |
| 20 | 6.9573 | 2.15 | 1.48749 / 70.23 | element 10 |
| 21 | -18.4789 | 0.8 | 1.79504 / 28.54 | element 11 |
| 22 | 5.7682 | d22 | air |  |
| 23 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.8966 | 3.374E-05 | -2.5195E-07 | 2.9256E-09 | -2.3805E-11 |
| 8 | -9.9802 | 1.2224E-03 | -3.6939E-05 | 1.5818E-06 | -1.8716E-08 |
| 13 | -0.6371 | 2.1443E-05 | 9.5031E-06 | -4.2244E-07 | 3.9902E-08 |
| 19 | 4.7565 | 7.8405E-04 | 1.728E-05 | -2.5355E-07 | 2.9997E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0065 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00918 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_1` (calculated 0.579626): Bf printed as a constant 0.59; the paraxial focus
  of the printed table is 0.5796.
- **Doubtful value** `bf_2` (calculated 0.575451): Bf printed as a constant 0.59; the paraxial focus
  of the printed table is 0.5755.
- **Doubtful value** `bf_3` (calculated 0.573606): Bf printed as a constant 0.59; the paraxial focus
  of the printed table is 0.5736.
