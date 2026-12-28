# Miniature camera lens, 6 elements, 3.344 mm, f/2.2

- lens: US9291798B2/example-7
- source: US9291798B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.344
- f_number: 2.2
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.344 mm at f/2.2, with a half field of 40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 2.121 | 0.537 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -5.395 | 0.024 | air | asphere |
| 4 | 6.363 | 0.3 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 1.929 | 0.297 | air | asphere |
| 6 | 10.412 | 0.438 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -9.392 | 0.267 | air | asphere |
| 8 | -1.661 | 0.696 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -0.895 | 0.025 | air | asphere |
| 10 | 7.621 | 0.36 | 1.6349 / 23.97 | element 5, asphere |
| 11 | 3.371 | 0.071 | air | asphere |
| 12 | 2.819 | 0.532 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 1.076 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.564 / 51.3 |  |
| 15 | infinity | 0.566 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.267E-02 | -1.747E-02 | 9.84E-03 | -7.903E-02 | 0 | 0 | 0 |
| 3 | 0 | 7.401E-02 | -1.34E-01 | -1.367E-01 | 1.031E-01 | 0 | 0 | 0 |
| 4 | 0 | -2.585E-02 | 7.707E-02 | -3.873E-01 | 2.664E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.496E-01 | 2.317E-01 | -3.189E-01 | 1.591E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.198E-01 | 8.765E-03 | -7.044E-02 | 1.044E-01 | 0 | 0 | 0 |
| 7 | 0 | -4.751E-02 | -9.571E-03 | -2.603E-02 | 4.047E-02 | 0 | 0 | 0 |
| 8 | 0 | 7.918E-02 | 6.63E-02 | -1.091E-02 | -3.372E-03 | 0 | 0 | 0 |
| 9 | -2.828 | -1.022E-01 | 7.339E-02 | 5.185E-03 | -6.402E-03 | 2.598E-04 | -4.966E-05 | 0 |
| 10 | 0 | -1.973E-02 | -1.431E-02 | 3.596E-03 | -2.139E-03 | 4.259E-04 | 0 | 0 |
| 11 | 0 | -4.227E-02 | -2.868E-03 | 7.17E-04 | -3.99E-05 | 4.923E-05 | -7.958E-06 | 0 |
| 12 | 0 | -1.066E-01 | 1.736E-02 | 7.206E-04 | -5.154E-04 | 3.437E-05 | 2.717E-06 | -3.005E-07 |
| 13 | -5.803 | -5.608E-02 | 1.313E-02 | -2.402E-03 | 2.697E-04 | -1.935E-05 | 9.1E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.344 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.9 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
