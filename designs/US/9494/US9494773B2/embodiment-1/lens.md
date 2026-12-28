# Miniature camera lens, 5 elements, 3.81 mm, f/2.52

- lens: US9494773B2/embodiment-1
- source: US9494773B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.52
- half_field_deg: 35.78
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.52, with a half field of 35.78 degrees.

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
- Half field: 35.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.654 | 0.549 | 1.5351 / 56.12 | element 1, asphere |
| 3 | -6.619 | 0.025 | air | asphere |
| 4 | 12.424 | 0.3 | 1.6355 / 23.91 | element 2, asphere |
| 5 | 2.211 | 0.474 | air | asphere |
| 6 | -10.44 | 0.416 | 1.5351 / 56.12 | element 3, asphere |
| 7 | -3.131 | 0.137 | air | asphere |
| 8 | -1.432 | 0.354 | 1.5351 / 56.12 | element 4, asphere |
| 9 | -1.588 | 0.237 | air | asphere |
| 10 | 2.324 | 0.897 | 1.5351 / 56.12 | element 5, asphere |
| 11 | 1.386 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.802 | 2.749E-02 | 1.542E-02 | -4.323E-02 | -3.872E-02 | -8.698E-03 | 0 | 0 |
| 3 | 13.51 | 8.503E-02 | -2.531E-01 | 2.421E-01 | -1.266E-01 | 6.959E-03 | 0 | 0 |
| 4 | 0 | 3.58E-02 | -3.023E-02 | -1.422E-01 | 3.071E-01 | -1.103E-01 | 0 | 0 |
| 5 | 1.732 | -5.643E-02 | 2.019E-01 | -3.714E-01 | 3.347E-01 | -7.921E-02 | 0 | 0 |
| 6 | 2.721 | -1.233E-01 | -2.662E-02 | 1.753E-01 | -6.943E-02 | -3.9E-02 | -1.2E-04 | 0 |
| 7 | 0 | -5.166E-02 | -5.871E-02 | 1.167E-01 | -3.459E-02 | -8.978E-05 | -1.079E-04 | 0 |
| 8 | -7.532 | 9.012E-02 | -2.566E-02 | -7.473E-02 | 7.815E-02 | -2.09E-02 | 1.201E-07 | 0 |
| 9 | -7.834 | -6.513E-02 | 1.526E-01 | -1.634E-01 | 8.855E-02 | -1.828E-02 | 5.355E-04 | 0 |
| 10 | 0 | -2.554E-01 | 6.449E-02 | -4.635E-03 | 5.666E-05 | -5.779E-05 | -1.643E-08 | 0 |
| 11 | -2.882 | -1.41E-01 | 6.493E-02 | -2.209E-02 | 4.791E-03 | -5.93E-04 | 3.281E-05 | -2.714E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.78 deg | 2.791 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
