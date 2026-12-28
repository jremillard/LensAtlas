# Miniature camera lens, 5 elements, 7.502 mm, f/1.88

- lens: US9042035B2/embodiment-8
- source: US9042035B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.502
- f_number: 1.88
- half_field_deg: 33.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.502 mm at
f/1.88, with a half field of 33.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.033 | 1.47 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -20.091 | 0 | air | asphere |
| 3 | infinity | 0.47 | air | stop |
| 4 | -5.764 | 0.6 | 1.65055 / 21.53 | element 2, asphere |
| 5 | -600 | 0.574 | air | asphere |
| 6 | 3.949 | 0.89 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 10.172 | 0.834 | air | asphere |
| 8 | -4.247 | 1.28 | 1.53113 / 55.75 | element 4, asphere |
| 9 | -1.791 | 0.576 | air | asphere |
| 10 | -11755 | 0.7 | 1.53113 / 55.75 | element 5, asphere |
| 11 | 1.927 | 0.604 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.814E-03 | -6.805E-04 | 1.399E-04 | -6.015E-05 | 0 |
| 2 | 0 | -2.928E-03 | -6.194E-04 | -4.257E-04 | 4.884E-05 | 0 |
| 4 | 0 | 7.982E-03 | -6.497E-04 | -5.815E-04 | 1.134E-04 | 0 |
| 5 | 0 | -3.242E-03 | 1.933E-03 | -5.643E-04 | 5.448E-05 | 0 |
| 6 | 0 | -1.864E-02 | 4.787E-04 | -1.642E-04 | -1.401E-05 | 0 |
| 7 | 0 | 2.786E-04 | -2.883E-03 | 2.854E-04 | -3.719E-05 | 0 |
| 8 | 0 | 1.222E-02 | -1.449E-03 | -1.396E-04 | -1.283E-06 | 0 |
| 9 | -3.817 | -1.194E-02 | 3.362E-03 | -7.116E-04 | 4.989E-05 | 0 |
| 10 | -0.000000005674 | -2.367E-02 | 2.369E-03 | -3.634E-04 | 2.046E-05 | 0 |
| 11 | -6.846 | -1.38E-02 | 1.253E-03 | -1.115E-04 | 5.128E-06 | -9.891E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.502 | mm | 0.03 | printed | TABLE-US-00023 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.002 | mm | 0.00801 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.24 deg | 4.84 | mm | 0.0968 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
