# Miniature camera lens, 5 elements, 4.606 mm, f/2.22

- lens: US9417432B2/example-1
- source: US9417432B2
- example: Example 1, TABLE-US-00001 in text.md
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
| 1 | infinity | -0.27 | air | stop |
| 2 | 2 | 0.7 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -19.415 | 0.039 | air | asphere |
| 4 | 8.583 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.352 | 0.436 | air | asphere |
| 6 | 11.465 | 0.664 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 24.906 | 0.489 | air | asphere |
| 8 | -9.05 | 0.711 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -1.43 | 0.44 | air | asphere |
| 10 | -17.139 | 0.554 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.561 | 0.347 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.854 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1839 | 2.229E-03 | -2.415E-02 | 3.548E-02 | -3.765E-02 | 1.902E-02 | -6.82E-03 |
| 3 | 0 | -1.094E-01 | 3.805E-01 | -5.449E-01 | 3.484E-01 | -1.1E-01 | 1.434E-02 |
| 4 | 0 | -2.342E-01 | 6.868E-01 | -9.523E-01 | 6.738E-01 | -2.47E-01 | 4.078E-02 |
| 5 | -7.594 | -8.591E-02 | 3.318E-01 | -4.117E-01 | 2.795E-01 | -9.261E-02 | 1.247E-02 |
| 6 | 0 | -8.517E-02 | 2.182E-02 | -2.443E-03 | -7.379E-03 | 6.524E-03 | 0 |
| 7 | 0 | -5.156E-02 | -1.586E-02 | 1.093E-02 | -7.391E-03 | 2.645E-03 | 0 |
| 8 | 0 | 1.95E-02 | -3.241E-03 | -5.452E-03 | 1.946E-03 | -2.215E-04 | 0 |
| 9 | -1.995 | 6.957E-02 | -4.168E-02 | 2.57E-02 | -7.904E-03 | 1.131E-03 | -6.213E-05 |
| 10 | 0 | -4.731E-02 | 5.263E-05 | 4.243E-03 | -9.383E-04 | 8.324E-05 | -2.747E-06 |
| 11 | -6.564 | -4.413E-02 | 1.101E-02 | -2.123E-03 | 2.581E-04 | -1.827E-05 | 5.651E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.606 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.2 deg | 3.936 | mm | 0.0787 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
