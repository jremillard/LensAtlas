# Miniature camera lens, 5 elements, 4.606 mm, f/2.22

- lens: US9417432B2/example-3
- source: US9417432B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.606
- f_number: 2.22
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.606 mm at f/2.22, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 2 | 0.719 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -20.333 | 0.03 | air | asphere |
| 4 | 7.719 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.297 | 0.438 | air | asphere |
| 6 | 14.026 | 0.669 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 40.452 | 0.516 | air | asphere |
| 8 | -8.157 | 0.658 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -1.411 | 0.44 | air | asphere |
| 10 | -15.646 | 0.562 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.587 | 0.347 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2653 | 1.927E-03 | -2.047E-02 | 2.727E-02 | -2.654E-02 | 1.267E-02 | -4.978E-03 |
| 3 | 0 | -1.145E-01 | 4.459E-01 | -6.947E-01 | 5.145E-01 | -2.036E-01 | 3.597E-02 |
| 4 | 0 | -2.377E-01 | 7.254E-01 | -1.067E+00 | 8.224E-01 | -3.439E-01 | 6.574E-02 |
| 5 | -7.552 | -7.47E-02 | 3.013E-01 | -3.709E-01 | 2.513E-01 | -8.485E-02 | 1.219E-02 |
| 6 | 0 | -7.855E-02 | 2.115E-02 | -7.147E-03 | -4.862E-04 | 3.973E-03 | 0 |
| 7 | 0 | -4.71E-02 | -1.628E-02 | 1.047E-02 | -6.98E-03 | 2.503E-03 | 0 |
| 8 | 0 | 1.909E-02 | -3.598E-03 | -3.623E-03 | 8.643E-04 | -5.326E-05 | 0 |
| 9 | -1.922 | 6.986E-02 | -4.374E-02 | 2.791E-02 | -8.935E-03 | 1.336E-03 | -7.7E-05 |
| 10 | 0 | -4.433E-02 | -1.543E-03 | 4.874E-03 | -1.083E-03 | 9.915E-05 | -3.407E-06 |
| 11 | -6.754 | -4.224E-02 | 1.007E-02 | -1.862E-03 | 2.158E-04 | -1.458E-05 | 4.347E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.606 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.2 deg | 3.936 | mm | 0.0787 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
