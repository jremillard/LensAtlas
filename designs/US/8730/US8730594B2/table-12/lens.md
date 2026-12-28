# Miniature camera lens, 4 elements, 3.51 mm, f/2.41

- lens: US8730594B2/table-12
- source: US8730594B2
- example: Table 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.41
- half_field_deg: 39.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.51 mm at
f/2.41, with a half field of 39.07 degrees.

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
- Half field: 39.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.162 | air | stop |
| 2 | 1.4359 | 0.664 | 1.5346 / 56.2 | element 1, asphere |
| 3 | 50.9998 | 0.085 | air | asphere |
| 4 | -7.9002 | 0.317 | 1.6355 / 23.9 | element 2, asphere |
| 5 | 11.0299 | 0.497 | air | asphere |
| 6 | -2.6488 | 0.749 | 1.5441 / 56 | element 3, asphere |
| 7 | -0.7212 | 0.212 | air | asphere |
| 8 | -2.0461 | 0.341 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 1.2353 | 0.485 | air | asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.54697273 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.079 | 1.951E-02 | 1.089E-02 | 1.176E-02 | -1.615E-01 | 0 | 0 | 0 |
| 3 | -97 | -1.662E-01 | -2.397E-01 | 3.418E-01 | -1.517E-01 | 0 | 0 | 0 |
| 4 | -26.19 | -9.826E-02 | -1.872E-01 | 3.005E-01 | 2.687E-01 | -2.657E-01 | 0 | 0 |
| 5 | 0.3248 | 1.144E-01 | -8.212E-02 | 2.459E-01 | -1.522E-01 | 9.541E-02 | 3.205E-02 | 0 |
| 6 | -1.66 | -4.829E-02 | 1.162E-02 | 3.507E-01 | -9.959E-01 | 8.245E-01 | -3.222E-02 | -2.362E-01 |
| 7 | -3.66123 | -1.604E-01 | 2.281E-01 | -1.421E-01 | 3.722E-02 | 3.641E-03 | -7.821E-03 | 2.056E-03 |
| 8 | -38.25 | -3.459E-02 | 7.723E-03 | -1.414E-04 | -5.914E-05 | 0 | 0 | 0 |
| 9 | -10.199 | -8.064E-02 | 3.968E-02 | -1.711E-02 | 4.791E-03 | -8.654E-04 | 8.924E-05 | -4.009E-06 |
| 11 | 0.3418 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
