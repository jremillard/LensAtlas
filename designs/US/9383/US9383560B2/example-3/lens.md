# Camera lens, 16 elements, 1 mm, f/1.61

- lens: US9383560B2/example-3
- source: US9383560B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.61
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 16 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.61,
with a half field of 35.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.784 | 0.2476 | 1.491 / 57.58 | element 1, asphere |
| 2 | 7.99 | 0.2261 | air | asphere |
| 3 | 2.895 | 0.1392 | 1.497 / 81.54 | element 2 |
| 4 | 1.7291 | 0.8282 | air |  |
| 5 | infinity | 0.1289 | 1.58913 / 61.14 | element 3 |
| 6 | 11.1718 | 0.3375 | air |  |
| 7 | -4.2294 | 0.1186 | 1.69895 / 30.13 | element 4 |
| 8 | 3.8682 | 2.3432 | air |  |
| 9 | -47.8392 | 0.3496 | 1.7859 / 44.2 | element 5 |
| 10 | -4.9583 | 0.0625 | air |  |
| 11 | 5.0622 | 0.31 | 1.804 / 46.57 | element 6 |
| 12 | 27.803 | 0.601 | air |  |
| 13 | 3.8589 | 0.4383 | 1.7725 / 49.6 | element 7 |
| 14 | -7.3021 | 0.1239 | 1.56384 / 60.67 | element 8 |
| 15 | 7.3788 | 0.6821 | air |  |
| 16 | -10.0913 | 0.1039 | 1.713 / 53.87 | element 9 |
| 17 | 4.0912 | 1.4715 | air |  |
| 18 | 4.1957 | 0.0605 | 1.80518 / 25.42 | element 10 |
| 19 | 2.3274 | 0.0804 | air |  |
| 20 | 5.9084 | 0.2063 | 1.7859 / 44.2 | element 11 |
| 21 | -3.6379 | 0.0988 | air |  |
| 22 | -1.7201 | 0.0913 | 1.7552 / 27.51 | element 12 |
| 23 | 2.4768 | 0.3439 | 1.618 / 63.33 | element 13 |
| 24 | -2.5252 | 0.3825 | air |  |
| 25 | 7.3269 | 0.305 | 1.497 / 81.54 | element 14 |
| 26 | -4.1728 | 0.0155 | air |  |
| 27 | 20.196 | 0.1676 | 1.80518 / 25.42 | element 15 |
| 28 | -20.7146 | 0.1132 | air |  |
| 29 | 7.9827 | 0.3056 | 1.713 / 53.87 | element 16 |
| 30 | -4.6811 | 0.7994 | air |  |
| 31 | infinity | 1.4956 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.035427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 87.9885 | 1.33243E-02 | -1.97178E-03 | -1.72635E-04 | -4.52789E-04 | 4.03943E-05 | -4.91652E-06 | 1.87561E-06 |
| 2 | -0.558687 | 3.09175E-03 | 3.64395E-04 | -3.38774E-04 | -5.97589E-04 | -3.20819E-04 | 1.65023E-04 | -3.31414E-06 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 1 | -2.63632E-06 | 1.58183E-06 | -1.45694E-07 | -1.30284E-07 | -1.41964E-08 |
| 2 | -3.86767E-06 | 5.03858E-07 | -7.53136E-08 | 1.60581E-07 | -7.6097E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.821 | mm | 0.00728 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.1 deg | 0.6963 | mm | 0.0139 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
