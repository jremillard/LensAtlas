# Zoom lens, 17 elements, 16.81 to 194.13 mm, f/3.32 to 5.66

- lens: US9134512B2/embodiment-7
- source: US9134512B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.81 to 194.13
- f_number: 3.32 to 5.66
- half_field_deg: 39.07 to 4.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 2 aspheric surfaces. The focal length is 16.81 to 194.13 mm at
f/3.32 to 5.66, with a half field of 39.07 to 4.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.81 | 3.32 | 39.07 | 1 | 31.64 | 2 | 7.17 | 2.02 | 38.68 |
| 2 | 47.39 | 4.46 | 16.07 | 28.34 | 16.25 | 2.1 | 4.76 | 1.1 | 57.24 |
| 3 | 194.13 | 5.66 | 4.02 | 55.55 | 1.29 | 4.34 | 0.99 | 1 | 73.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.3 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 60.73 | 10.5 | 1.497 / 81.5 | element 2 |
| 3 | -442.264 | 0.1 | air |  |
| 4 | 57.694 | 6.2 | 1.603 / 65.4 | element 3 |
| 5 | 293.297 | d5 | air |  |
| 6 | 62.842 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 17.194 | 6.2 | air |  |
| 8 | -44.702 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 37.538 | 0.1 | air |  |
| 10 | 29.115 | 4.8 | 1.84666 / 23.9 | element 6 |
| 11 | -43.87 | 1 | air |  |
| 12 | -28.464 | 1 | 1.603 / 65.4 | element 7 |
| 13 | 148.35 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 18.675 | 3.2 | 1.51633 / 64.1 | element 8 |
| 16 | -33.73 | 1 | 1.83481 / 42.7 | element 9 |
| 17 | 1510.611 | d17 | air | asphere |
| 18 | -22.929 | 1.13 | 1.62041 / 60.3 | element 10 |
| 19 | 74.851 | 2.25 | 1.8061 / 33.3 | element 11 |
| 20 | -115.242 | d20 | air |  |
| 21 | 123.011 | 3.3 | 1.603 / 65.4 | element 12, asphere |
| 22 | -19.574 | 0.1 | air |  |
| 23 | 111.247 | 4.2 | 1.497 / 81.5 | element 13 |
| 24 | -18.838 | 1 | 1.8061 / 33.3 | element 14 |
| 25 | -749.449 | 0.1 | air |  |
| 26 | 50 | 3.1 | 1.603 / 65.4 | element 15 |
| 27 | -51.026 | d27 | air |  |
| 28 | 109.537 | 2 | 1.80809 / 22.8 | element 16 |
| 29 | -103.657 | 1.1 | 1.83481 / 42.7 | element 17 |
| 30 | 30.074 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 9.37673E-06 | 6.44817E-08 | -5.16882E-10 |
| 21 | 0 | -2.63449E-05 | 4.22269E-08 | -2.50996E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.81 | mm | 0.0672 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 47.39 | mm | 0.19 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 194.13 | mm | 0.777 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
