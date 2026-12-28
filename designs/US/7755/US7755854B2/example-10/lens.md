# Miniature camera lens, 4 elements, 3.87 mm, f/2.88

- lens: US7755854B2/example-10
- source: US7755854B2
- example: Example 10, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.88
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.87 mm at f/2.88, with a half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.844 | 0.73 | 1.5318 / 56 | element 1, asphere |
| 3 | -3.673 | 0.21 | air | asphere |
| 4 | 6.996 | 0.45 | 1.583 / 30 | element 2, asphere |
| 5 | 1.676 | 0.38 | air | asphere |
| 6 | 645.499 | 0.94 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.527 | 0.68 | air | asphere |
| 8 | -53.467 | 0.51 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.654 | 0.4 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.55924 | -2.08976E-02 | -6.68657E-03 | -1.59126E-02 | 0 | 0 |
| 3 | -7.39959 | -3.67768E-02 | 2.65599E-02 | -3.03052E-02 | 0 | 0 |
| 4 | 17.32 | -8.8625E-02 | 7.14097E-02 | -2.32201E-02 | 0 | 0 |
| 5 | -1.67439 | -5.81163E-02 | 4.31558E-02 | -6.87337E-03 | -1.63073E-03 | 0 |
| 6 | 30 | 2.16515E-02 | 3.36649E-03 | 1.83147E-02 | -5.45106E-03 | 0 |
| 7 | -4.30385 | -7.12375E-02 | 4.15501E-02 | -1.55104E-03 | 5.50078E-03 | -2.58759E-04 |
| 8 | 30 | -1.669E-01 | 5.75819E-02 | 4.08086E-04 | -4.29096E-03 | 7.17894E-04 |
| 9 | -7.43804 | -9.50717E-02 | 2.57742E-02 | -5.09659E-03 | 6.7332E-04 | -5.84E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.51 | mm | 0.006 | printed | TABLE-US-00028 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.5 deg | 2.24 | mm | 0.0448 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
