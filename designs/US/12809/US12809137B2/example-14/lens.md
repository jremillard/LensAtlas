# Zoom lens, 11 elements, 12.21 to 23.69 mm, f/5.16 to 6.74

- lens: US12809137B2/example-14
- source: US12809137B2
- example: Example 14, TABLE-US-00040 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.21 to 23.69
- f_number: 5.16 to 6.74
- half_field_deg: 54.3 to 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 11 elements and 7 aspheric surfaces. The focal length is 12.21 to 23.69
mm at f/5.16 to 6.74, with a half field of 54.3 to 30.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.21 | 5.16 | 54.3 | 18.65 | 1.02 | 14.16 | 10.96 |
| 2 | 17.27 | 5.81 | 39.7 | 7.66 | 4.25 | 12.1 | 13.55 |
| 3 | 23.69 | 6.74 | 30.2 | 0.96 | 7.91 | 4.82 | 22.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.0063 | 1.4847 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5889 | 5.9423 | air |  |
| 3 | 124.6995 | 1.6631 | 1.54436 / 56.03 | element 2, asphere |
| 4 | 9.6067 | 5.8857 | air | asphere |
| 5 | 58.442 | 2.7579 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 222.1949 | d6 | air | asphere |
| 7 | -73.5027 | 2.4999 | 1.54436 / 56.03 | element 4, asphere |
| 8 | -14.4329 | 6.9965 | air | asphere |
| 9 | infinity | 2.2789 | air | stop |
| 10 | 10.6602 | 3.7354 | 1.43875 / 94.66 | element 5 |
| 11 | -8.694 | 0.4883 | 1.883 / 39.22 | element 6 |
| 12 | 37.1113 | 1.4517 | air |  |
| 13 | 38.7637 | 2.403 | 1.60342 / 38.03 | element 7 |
| 14 | -9.357 | 0.0498 | air |  |
| 15 | -92.9511 | 2.4658 | 1.52841 / 76.45 | element 8 |
| 16 | -7.7275 | 0.5 | 1.72916 / 54.68 | element 9 |
| 17 | -27.2595 | d17 | air | asphere |
| 18 | 35.8231 | 0.4648 | 1.77535 / 50.31 | element 10 |
| 19 | 14.4853 | d19 | air |  |
| 20 | -13.6641 | 0.9998 | 1.48749 / 70.24 | element 11 |
| 21 | -16.4636 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.4352238E-04 | -1.2621186E-06 | 4.3160907E-09 | 0 |
| 4 | 0 | 1.8003658E-05 | -2.1692614E-07 | -3.3328091E-08 | 3.4281449E-11 |
| 5 | 0 | -2.8775269E-04 | -1.041213E-06 | -1.0930508E-08 | 1.6329655E-10 |
| 6 | 0 | -2.8073833E-04 | -7.8421313E-07 | 1.3066798E-08 | -3.8094602E-11 |
| 7 | 0 | -2.9330193E-04 | -1.9971326E-06 | -1.6088401E-08 | -3.0850278E-09 |
| 8 | 0 | -2.1988579E-04 | -1.6966843E-06 | 9.3827963E-09 | -2.5648487E-09 |
| 17 | 0 | 9.0665436E-05 | 9.57801E-07 | -1.635375E-08 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.21 | mm | 0.0488 | printed | TABLE-US-00040 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.96 | mm | 0.0438 | printed | TABLE-US-00040 or the text next to it |
| f_2 | focal length | position 2 | 17.27 | mm | 0.0691 | printed | TABLE-US-00040 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.55 | mm | 0.0542 | printed | TABLE-US-00040 or the text next to it |
| f_3 | focal length | position 3 | 23.69 | mm | 0.0948 | printed | TABLE-US-00040 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.61 | mm | 0.0904 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
