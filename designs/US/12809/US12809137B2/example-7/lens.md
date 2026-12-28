# Zoom lens, 10 elements, 11.36 to 26.12 mm, f/5.11 to 6.63

- lens: US12809137B2/example-7
- source: US12809137B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.36 to 26.12
- f_number: 5.11 to 6.63
- half_field_deg: 55.8 to 26.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 6 aspheric surfaces. The focal length is 11.36 to 26.12
mm at f/5.11 to 6.63, with a half field of 55.8 to 26.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 11.36 | 5.11 | 55.8 | 23.17 | 12.7 | 1.25 | 17.53 |
| 2 | 16.06 | 5.73 | 42.4 | 12.46 | 11.4 | 3.15 | 21.76 |
| 3 | 26.12 | 6.63 | 26.7 | 0.67 | 9.84 | 14.19 | 18.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1549 | 1.0074 | 1.6516 / 58.54 | element 1 |
| 2 | 15.0603 | 4.644 | air |  |
| 3 | 24.5707 | 0.6467 | 1.64 / 60.08 | element 2 |
| 4 | 11.7364 | 6.5085 | air |  |
| 5 | 91.3532 | 0.8749 | 1.54436 / 56.03 | element 3, asphere |
| 6 | 21.3895 | 0.6649 | air | asphere |
| 7 | 42.9233 | 1.7135 | 1.95906 / 17.47 | element 4 |
| 8 | 89.9532 | d8 | air |  |
| 9 | 9.5846 | 1.7024 | 1.66121 / 20.35 | element 5, asphere |
| 10 | 18.0273 | 0.1888 | air | asphere |
| 11 | 29.5851 | 0.7465 | 2.00272 / 19.32 | element 6 |
| 12 | 10.7466 | 0.3099 | air |  |
| 13 | 18.7253 | 1.7718 | 1.72916 / 54.68 | element 7 |
| 14 | -26.1858 | 0.3979 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -225.8891 | 3.26 | 1.497 / 81.54 | element 8 |
| 17 | -9.6927 | 0.7499 | 1.90525 / 35.04 | element 9 |
| 18 | -12.178 | d18 | air |  |
| 19 | -20.8224 | 2.7458 | 1.54436 / 56.03 | element 10, asphere |
| 20 | -62.0097 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -5.9755217E-06 | 6.1678896E-08 | -2.9075639E-09 | 3.5816906E-11 | -1.8225297E-13 |
| 6 | 0 | -4.4705476E-05 | -2.2801537E-07 | 7.8969626E-10 | -8.9221503E-12 | -5.3187853E-14 |
| 9 | 0 | 1.6138717E-05 | -1.2522888E-07 | 3.51492E-08 | -4.4555075E-10 | 0 |
| 10 | 0 | 6.2618362E-05 | 7.4092425E-07 | -2.0139856E-08 | 1.2338528E-09 | 0 |
| 19 | 0 | 6.9220809E-05 | 7.9362784E-07 | -3.7402804E-08 | 6.1379722E-10 | -3.9212122E-12 |
| 20 | 0 | 1.4805795E-04 | 1.9672505E-07 | -9.4639577E-09 | 1.512274E-10 | -8.6798362E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.36 | mm | 0.0454 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.53 | mm | 0.0701 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 16.06 | mm | 0.0642 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.76 | mm | 0.087 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 26.12 | mm | 0.104 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.93 | mm | 0.0757 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
