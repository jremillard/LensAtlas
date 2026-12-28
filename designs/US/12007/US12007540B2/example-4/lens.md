# Zoom lens, 17 elements, 72.094 to 291.237 mm, f/4.11 to 5.77

- lens: US12007540B2/example-4
- source: US12007540B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.094 to 291.237
- f_number: 4.11 to 5.77
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.094 to 291.237 mm at f/4.11 to 5.77, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.094 | 4.11 | 10.8 | 2 | 17.857 | 12.579 | 2.762 | 2.467 |
| 2 | 127.837 | 5.12 | 6.2 | 20.536 | 5.119 | 5.998 | 9.343 | 14.07 |
| 3 | 291.237 | 5.77 | 2.8 | 69.246 | 1.556 | 13.672 | 1.669 | 32.676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.26117 | 2 | 1.6727 / 32.1 | element 1 |
| 2 | 85.06607 | 5.601 | 1.48749 / 70.44 | element 2 |
| 3 | -2696.45183 | 0.15 | air |  |
| 4 | 103.8497 | 4.518 | 1.48749 / 70.44 | element 3 |
| 5 | 3288.48649 | d5 | air |  |
| 6 | 139.335 | 1 | 1.51633 / 64.14 | element 4 |
| 7 | 53.34289 | 4.168 | 1.59282 / 68.62 | element 5 |
| 8 | -138.85038 | 4.725 | air |  |
| 9 | -338.7883 | 1.01 | 1.755 / 52.32 | element 6 |
| 10 | 18.49718 | 3.388 | 1.85896 / 22.73 | element 7 |
| 11 | 33.26072 | 4.092 | air |  |
| 12 | -32.57949 | 1 | 1.83481 / 42.74 | element 8 |
| 13 | -617.14849 | d13 | air |  |
| 14 | 29.88691 | 5.667 | 1.4971 / 81.56 | element 9, asphere |
| 15 | -94.36738 | 0.15 | air | asphere |
| 16 | 43.56314 | 1 | 1.834 / 37.21 | element 10 |
| 17 | 21.30614 | 7.01 | 1.497 / 81.54 | element 11 |
| 18 | -52.27336 | 5.107 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 24.80187 | 1 | 1.85896 / 22.73 | element 12 |
| 21 | 15.47758 | 4.853 | 1.62004 / 36.26 | element 13 |
| 22 | 604.58203 | d22 | air |  |
| 23 | 59.46758 | 1 | 1.8515 / 40.78 | element 14 |
| 24 | 14.54075 | 2.23 | air |  |
| 25 | -377.81871 | 1 | 1.51633 / 64.14 | element 15 |
| 26 | 10.92511 | 3.169 | 1.58144 / 40.75 | element 16 |
| 27 | 71.97016 | d27 | air |  |
| 28 | -61.70062 | 2.505 | 1.71736 / 29.52 | element 17 |
| 29 | -33.29 | 32.417 | air |  |
| 30 | infinity | 2.85 | 1.54763 / 54.99 |  |
| 31 | infinity | 1.083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -4.0329397E-06 | -2.994625E-07 | 2.0050489E-08 | 3.3709556E-09 | -2.8068678E-10 | -7.6798252E-12 | 9.1678054E-13 |
| 15 | 0 | 8.7484339E-06 | -1.8228946E-07 | -8.8408156E-09 | 5.69254E-09 | -2.9622932E-10 | -1.599905E-11 | 1.2516046E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.094 | mm | 0.288 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 127.837 | mm | 0.511 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 291.237 | mm | 1.16 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
