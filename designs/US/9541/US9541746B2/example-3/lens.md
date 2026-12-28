# Camera lens, 13 elements, 35.32 mm, f/1.45

- lens: US9541746B2/example-3
- source: US9541746B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.32
- f_number: 1.45
- half_field_deg: 31.49
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 13 elements and 3 aspheric surfaces. The focal length is 35.32 mm at
f/1.45, with a half field of 31.49 degrees.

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
- Half field: 31.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 313.955 | 2.5 | 1.60311 / 60.6 | element 1 |
| 2 | 32.83 | 9.62 | air |  |
| 3 | -126.074 | 4.9 | 1.80809 / 22.8 | element 2 |
| 4 | -48.795 | 7.36 | air |  |
| 5 | -31.756 | 1.9 | 1.84666 / 23.9 | element 3 |
| 6 | 146.052 | 3.17 | 1.90366 / 31.3 | element 4 |
| 7 | -165.231 | 0.2 | air |  |
| 8 | 555.263 | 4.88 | 1.804 / 46.6 | element 5, asphere |
| 9 | -55.357 | 0.2 | air |  |
| 10 | 72.569 | 8.04 | 1.59282 / 68.6 | element 6 |
| 11 | -41.887 | 0.99 | air |  |
| 12 | 104.844 | 3.25 | 1.80809 / 22.8 | element 7 |
| 13 | -163.599 | 1.5 | 1.7725 / 49.6 | element 8 |
| 14 | 36.729 | 12.59 | air | asphere |
| 15 | infinity | 0.8 | air | stop |
| 16 | 88.618 | 4.86 | 1.883 / 40.8 | element 9 |
| 17 | -66.425 | 0.2 | air |  |
| 18 | -325.097 | 1.3 | 1.51742 / 52.4 | element 10 |
| 19 | 26.877 | 8.06 | air |  |
| 20 | -19.484 | 1.5 | 1.80809 / 22.8 | element 11 |
| 21 | 129.08 | 5.69 | 1.804 / 46.6 | element 12 |
| 22 | -34.326 | 0.15 | air |  |
| 23 | -9537.864 | 6.31 | 1.854 / 40.4 | element 13 |
| 24 | -30.333 | 38.09 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -5.36445E-06 | -4.17964E-09 | 1.64736E-11 | -4.52672E-14 | 3.32215E-17 |
| 14 | 0 | 1.66531E-06 | 1.15469E-08 | -9.85511E-11 | 4.2039E-13 | -6.27804E-16 |
| 24 | 0 | 4.43873E-06 | -4.79289E-09 | 3.43315E-11 | -8.03719E-14 | 7.93139E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.32 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.09 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.49 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 21.1544): the printed height is that without distortion.
