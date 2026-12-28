# Zoom lens, 7 elements, 4.44 to 19.85 mm, f/2.83 to 6.1

- lens: US8085478B2/embodiment-4
- source: US8085478B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.44 to 19.85
- f_number: 2.83 to 6.1
- half_field_deg: 36.89 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.44 to 19.85 mm
at f/2.83 to 6.1, with a half field of 36.89 to 11.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.44 | 2.83 | 36.89 | 14.12 | 3.33 | 4.22 |
| 2 | 7.43 | 3.86 | 27.54 | 7.23 | 7.13 | 4.15 |
| 3 | 19.85 | 6.1 | 11.05 | 0.8 | 22.46 | 3.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.005 | 1.05 | 1.83 / 42 | element 1, asphere |
| 2 | 7.031 | 2.02 | air | asphere |
| 3 | 11.901 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 35.445 | d4 | air |  |
| 5 | 5.46 | 1.56 | 1.83 / 42 | element 3, asphere |
| 6 | 2137.403 | 0.2 | air |  |
| 7 | 7.682 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | -41.26 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.553 | 0.82 | air |  |
| 10 | 25.89 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -57.751 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 45.596 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -15.839 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -49.113 | 9.27734E-05 | 2.92261E-06 | -8.67939E-08 | 5.40258E-10 |
| 2 | -2.36588 | 1.34626E-03 | -2.27576E-05 | 9.4391E-07 | -1.87509E-08 |
| 5 | -0.255556 | -3.61259E-04 | -7.9165E-06 | 4.71901E-07 | -3.04645E-08 |
| 13 | -408.129 | 4.18136E-04 | -3.33793E-05 | 1.21214E-06 | -1.8308E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.44 | mm | 0.0178 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.22 | mm | 0.0169 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.89 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.43 | mm | 0.0297 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.15 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.54 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.85 | mm | 0.0794 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.92 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.05 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.90247), `ih_2` (calculated 3.64524): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.95112): printed BF 3.92 against paraxial focus 3.951 of
  the printed (rounded) table.
