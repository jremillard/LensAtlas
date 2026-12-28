# Camera lens, 16 elements, 24 mm, f/1.4

- lens: US11493730B2/example-1
- source: US11493730B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 1.4
- half_field_deg: 42.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 16 elements and 2 aspheric surfaces. The focal length is 24 mm at f/1.4, with a half field of
42.03 degrees.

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
- Half field: 42.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.322 | 2.43 | 2.0033 / 28.3 | element 1 |
| 2 | 29.96 | 7.03 | air |  |
| 3 | 65.214 | 5.11 | 2.0033 / 28.3 | element 2 |
| 4 | 57437.58 | 0.1 | air |  |
| 5 | 279.951 | 2 | 1.497 / 81.5 | element 3 |
| 6 | 21.819 | 13.69 | air |  |
| 7 | 104.64 | 3.3 | 2.0033 / 28.3 | element 4 |
| 8 | -84.046 | 0.1 | air |  |
| 9 | -123.59 | 1.35 | 1.58913 / 61.1 | element 5 |
| 10 | 49.294 | 5.4 | air | asphere |
| 11 | -28.05 | 1.35 | 1.53172 / 48.8 | element 6 |
| 12 | 40.947 | 6.62 | 1.83481 / 42.7 | element 7 |
| 13 | -40.305 | 4.26 | air |  |
| 14 | 311.122 | 1.35 | 1.963 / 24.1 | element 8 |
| 15 | 25.966 | 7.31 | 1.6779 / 55.3 | element 9 |
| 16 | -66.718 | 0.5 | air |  |
| 17 | infinity | 9.65 | air | stop |
| 18 | 35.178 | 8 | 1.755 / 52.3 | element 10 |
| 19 | -111.684 | 0.5 | air |  |
| 20 | -296.741 | 1.35 | 1.69895 / 30.1 | element 11 |
| 21 | 29.204 | 4.91 | air |  |
| 22 | 40.211 | 4.44 | 1.80518 / 25.4 | element 12 |
| 23 | -172.747 | 0.1 | air |  |
| 24 | 86.897 | 3.16 | 1.43875 / 94.7 | element 13 |
| 25 | -124.943 | 0.1 | air |  |
| 26 | 52.038 | 1.35 | 1.8081 / 22.8 | element 14 |
| 27 | 26.285 | 0.81 | air |  |
| 28 | 31.167 | 2.88 | 1.43875 / 94.7 | element 15 |
| 29 | 69.698 | 4.5 | air |  |
| 30 | -57.029 | 1.35 | 1.854 / 40.4 | element 16, asphere |
| 31 | -231.103 | 15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.29359E-06 | 7.9842E-09 | -4.26039E-12 |
| 30 | 0 | -1.86747E-05 | -1.50666E-08 | -4.55141E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.03 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1982): the printed height is that without distortion.
