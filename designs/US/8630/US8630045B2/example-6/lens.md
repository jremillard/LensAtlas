# Zoom lens, 17 elements, 4.07 to 79.46 mm, f/1.66 to 2.88

- lens: US8630045B2/example-6
- source: US8630045B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.07 to 79.46
- f_number: 1.66 to 2.88
- half_field_deg: 40 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 4.07 to 79.46 mm at f/1.66 to 2.88, with a
half field of 40 to 2.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 4.07 | 1.66 | 40 | 0.9 | 45.45 | 12.46 | 6.82 |
| 2 | 79.46 | 2.88 | 2.25 | 44.76 | 1.59 | 12.59 | 6.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -322.585 | 2 | 1.805181 / 25.42 | element 1 |
| 2 | 80.8768 | 5.92 | air |  |
| 3 | 1009.7182 | 6.3 | 1.48749 / 70.23 | element 2 |
| 4 | -84.3103 | 0.1 | air |  |
| 5 | 88.5025 | 6.5 | 1.496999 / 81.54 | element 3 |
| 6 | -279.8801 | 0.1 | air |  |
| 7 | 45.9429 | 6 | 1.754999 / 52.32 | element 4 |
| 8 | 234.9593 | d8 | air |  |
| 9 | 56.7001 | 0.85 | 1.882997 / 40.76 | element 5 |
| 10 | 8.7015 | 4.5 | air |  |
| 11 | -28.6757 | 0.7 | 1.834807 / 42.71 | element 6 |
| 12 | 44.476 | 0.2 | air |  |
| 13 | 18.3892 | 4.81 | 1.805181 / 25.42 | element 7 |
| 14 | -17.3314 | 0.8 | 1.834807 / 42.71 | element 8 |
| 15 | 375.2044 | d15 | air |  |
| 16 | infinity | 3.5 | air | stop |
| 17 | 45.7184 | 0.81 | 1.805181 / 25.42 | element 9 |
| 18 | 13.2809 | 3 | 1.92286 / 20.88 | element 10 |
| 19 | 45.9938 | 2.5 | air |  |
| 20 | 92.5283 | 1 | 1.92286 / 18.9 | element 11 |
| 21 | 33.3587 | 0.8 | air |  |
| 22 | 23.2017 | 4 | 1.69098 / 52.97 | element 12, asphere |
| 23 | -32.7215 | 2.5 | air | asphere |
| 24 | -24.4779 | 0.8 | 1.712995 / 53.87 | element 13 |
| 25 | 205.5036 | d25 | air |  |
| 26 | -1292.6634 | 2.8 | 1.51633 / 64.14 | element 14 |
| 27 | -25.2528 | 0.1 | air |  |
| 28 | 41.5849 | 4.11 | 1.620411 / 60.29 | element 15 |
| 29 | -20.1408 | 0.8 | 1.84666 / 23.78 | element 16 |
| 30 | -136.7058 | 0.1 | air |  |
| 31 | 43.8526 | 2.8 | 1.712995 / 53.87 | element 17 |
| 32 | -155.6717 | d32 | air |  |
| 33 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 34 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 35 | infinity | 2.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 22 | -0.01149123 | 1.1550823E-04 | -6.7184844E-06 | -6.0432039E-06 | 6.2240179E-07 | 1.682842E-07 | -3.5332754E-08 | 1.7490082E-09 |
| 23 | 0.00067816 | 1.3910978E-04 | -1.7984312E-06 | 1.0013732E-06 | -5.1482595E-07 | 5.6552448E-08 | 3.8484238E-08 | -8.4757381E-09 |

| surface | A10 |
|---|---|
| 22 | 2.9543259E-11 |
| 23 | 5.0041292E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 79.46 | mm | 0.318 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
