# Zoom lens, 7 elements, 4.42 to 20.85 mm, f/2.88 to 6.05

- lens: US8085478B2/embodiment-2
- source: US8085478B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 20.85
- f_number: 2.88 to 6.05
- half_field_deg: 37 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.42 to 20.85 mm
at f/2.88 to 6.05, with a half field of 37 to 10.53 degrees. The table gives 3 positions.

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
| 1 | 4.42 | 2.88 | 37 | 13.34 | 3.28 | 4.17 |
| 2 | 7.64 | 3.98 | 26.88 | 6.39 | 7.07 | 4.12 |
| 3 | 20.85 | 6.05 | 10.53 | 0.35 | 22.4 | 3.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.129 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.455 | 1.84 | air | asphere |
| 3 | 9.481 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 20.781 | d4 | air |  |
| 5 | 5.694 | 1.56 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 72.752 | 0.2 | air |  |
| 7 | 7.145 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | -39.682 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.743 | 0.82 | air |  |
| 10 | 55.891 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -17.093 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 53.691 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -19.657 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -68.5575 | 3.78622E-05 | 2.0236E-06 | -4.70081E-08 | 2.52815E-10 |
| 2 | -2.49393 | 1.44227E-03 | -1.94554E-05 | 6.60863E-07 | -1.17492E-08 |
| 5 | -0.251823 | -2.88572E-04 | -6.45912E-06 | 2.41205E-07 | -1.45631E-08 |
| 13 | -866.414 | 4.57251E-04 | -3.29303E-05 | 1.21213E-06 | -1.8308E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.17 | mm | 0.0167 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.0 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.12 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.88 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 20.85 | mm | 0.0834 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.93 | mm | 0.0157 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.91871), `ih_2` (calculated 3.67914): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.95433): printed BF 3.93 against paraxial focus 3.954 of
  the printed (rounded) table.
