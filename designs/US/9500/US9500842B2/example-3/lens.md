# Zoom lens, 16 elements, 12.4 to 21.6 mm, f/4.1

- lens: US9500842B2/example-3
- source: US9500842B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 21.6
- f_number: 4.1
- half_field_deg: 60.18 to 45.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 12.4 to 21.6 mm
at f/4.1, with a half field of 60.18 to 45.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d31 |
|---|---|---|---|---|---|
| 1 | 12.4 | 4.1 | 60.18 | 31.25 | 38.82 |
| 2 | 17 | 4.1 | 51.84 | 12.68 | 47.32 |
| 3 | 21.6 | 4.1 | 45.05 | 2.02 | 55.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.263 | 3.5 | 1.883 / 40.8 | element 1 |
| 2 | 33.901 | 9 | air |  |
| 3 | 44.686 | 3.5 | 1.4971 / 81.6 | element 2 |
| 4 | 16.778 | 8.5 | air | asphere |
| 5 | 34.094 | 2.8 | 1.741 / 52.6 | element 3 |
| 6 | 21.772 | 7.31 | air | asphere |
| 7 | 58.936 | 2 | 1.497 / 81.5 | element 4 |
| 8 | 24.964 | 8.61 | air |  |
| 9 | -63.417 | 1.8 | 1.497 / 81.5 | element 5 |
| 10 | 37.699 | 3.31 | air |  |
| 11 | 39.346 | 6.36 | 1.6134 / 44.3 | element 6 |
| 12 | -83.133 | d12 | air |  |
| 13 | 26.485 | 1 | 1.85026 / 32.3 | element 7 |
| 14 | 15.747 | 3.2 | 1.61293 / 37 | element 8 |
| 15 | 7097.12 | 5.5 | air |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 1.62 | air | stop |
| 18 | 133.78 | 2.28 | 1.51633 / 64.1 | element 9 |
| 19 | -29.972 | 1.85 | air |  |
| 20 | -25.907 | 2.5 | 1.83481 / 42.7 | element 10 |
| 21 | 45.537 | 1.34 | air |  |
| 22 | 19.321 | 2.63 | 1.62588 / 35.7 | element 11 |
| 23 | 166.683 | 0.77 | air |  |
| 24 | 30.506 | 1 | 1.83481 / 42.7 | element 12 |
| 25 | 12.26 | 3.43 | 1.497 / 81.5 | element 13 |
| 26 | 43.74 | 1.1 | air |  |
| 27 | 19.807 | 5.03 | 1.497 / 81.5 | element 14 |
| 28 | -33.45 | 0.1 | air |  |
| 29 | -58.693 | 1.09 | 1.816 / 46.6 | element 15 |
| 30 | 14.771 | 5.95 | 1.58313 / 59.4 | element 16 |
| 31 | -40.357 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.63488 | -5.92565E-06 | -2.22698E-09 | -3.52898E-11 | 9.36132E-14 | -1.13043E-16 | 0 |
| 6 | -3.6497 | 4.35269E-05 | -7.11321E-08 | 2.1017E-10 | -4.31046E-13 | 5.27438E-16 | -7.4037E-20 |
| 31 | -9.1628 | 1.13483E-05 | -8.65072E-09 | 1.70277E-09 | -1.34283E-11 | 3.8867E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.82 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.18 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.32 | mm | 0.189 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.84 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.83 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 45.05 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
