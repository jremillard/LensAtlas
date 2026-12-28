# Zoom lens, 17 elements, 18.54 to 194.17 mm, f/3.45 to 5.66

- lens: US9134512B2/embodiment-5
- source: US9134512B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 194.17
- f_number: 3.45 to 5.66
- half_field_deg: 36.36 to 4.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 2 aspheric surfaces. The focal length is 18.54 to 194.17 mm at
f/3.45 to 5.66, with a half field of 36.36 to 4.02 degrees. The table gives 3 positions.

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
| 1 | 18.54 | 3.45 | 36.36 | 1 | 31.3 | 2 | 7.66 | 1.61 | 43.02 |
| 2 | 50.09 | 4.48 | 15.24 | 28.01 | 16.45 | 3.83 | 4.33 | 1.59 | 59.4 |
| 3 | 194.17 | 5.66 | 4.02 | 55.02 | 1.6 | 5.65 | 1 | 1 | 76.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.209 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 61.478 | 9.2 | 1.497 / 81.5 | element 2 |
| 3 | -328.477 | 0.1 | air |  |
| 4 | 54.425 | 5.6 | 1.497 / 81.5 | element 3 |
| 5 | 206.846 | d5 | air |  |
| 6 | 82.87 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 17.562 | 6.2 | air |  |
| 8 | -48.213 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 63.063 | 0.1 | air |  |
| 10 | 32.914 | 4.8 | 1.84666 / 23.9 | element 6 |
| 11 | -47.188 | 1 | air |  |
| 12 | -30.254 | 1 | 1.603 / 65.4 | element 7 |
| 13 | 79.574 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 19.573 | 3.2 | 1.51633 / 64.1 | element 8 |
| 16 | -35.591 | 1 | 1.804 / 46.6 | element 9 |
| 17 | 356.624 | d17 | air | asphere |
| 18 | -23.66 | 1.13 | 1.62041 / 60.3 | element 10 |
| 19 | 102.735 | 2.25 | 1.801 / 35 | element 11 |
| 20 | -89.943 | d20 | air |  |
| 21 | 108.954 | 3.3 | 1.603 / 65.4 | element 12, asphere |
| 22 | -21.06 | 0.1 | air |  |
| 23 | 112.509 | 4.2 | 1.497 / 81.5 | element 13 |
| 24 | -19.644 | 1 | 1.8061 / 33.3 | element 14 |
| 25 | -1936.602 | 0.1 | air |  |
| 26 | 50 | 3.1 | 1.603 / 65.4 | element 15 |
| 27 | -51.026 | d27 | air |  |
| 28 | 133.696 | 2 | 1.92286 / 18.9 | element 16 |
| 29 | -203.728 | 1.1 | 1.883 / 40.8 | element 17 |
| 30 | 32.244 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 7.68781E-06 | 4.33121E-08 | -3.05233E-10 |
| 21 | 0 | -2.30316E-05 | 3.15515E-08 | -1.52565E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50.09 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 194.17 | mm | 0.777 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
