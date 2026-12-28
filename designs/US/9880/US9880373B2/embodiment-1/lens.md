# Miniature camera lens, 5 elements, 6.29 mm, f/3

- lens: US9880373B2/embodiment-1
- source: US9880373B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 3
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.29 mm at f/3, with a half field of 24.9 degrees.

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
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.498 | air | stop |
| 2 | 1.36 | 0.983 | 1.515 / 56.5 | element 1, asphere |
| 3 | 8.299 | 0.255 | air | asphere |
| 4 | -3.382 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | -47.602 | 0.081 | air | asphere |
| 6 | infinity | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | infinity | 1.505 | air | asphere |
| 8 | -2.567 | 0.32 | 1.544 / 56 | element 4, asphere |
| 9 | 45.176 | 0.216 | air | asphere |
| 10 | 15.059 | 0.849 | 1.66 / 20.4 | element 5, asphere |
| 11 | infinity | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2001 | 6.0246E-02 | 1.6751E-02 | 4.0725E-03 | 3.12E-03 | 1.5104E-03 | 0 | 0 |
| 3 | -47.039 | 4.8948E-02 | -1.0033E-02 | -2.2803E-02 | -3.8013E-02 | 1.1314E-02 | 0 | 0 |
| 4 | -17.27 | 4.9917E-02 | -2.5978E-01 | 3.8058E-01 | -6.7434E-01 | 6.7813E-01 | -2.6045E-01 | 0 |
| 5 | -88.668 | 1.8884E-02 | -4.7281E-01 | 1.7524E-01 | 4.6336E-01 | -5.2948E-01 | 1.6669E-01 | 0 |
| 6 | 0 | -3.7609E-02 | -4.7122E-02 | -1.3504E+00 | 3.5253E+00 | -3.7789E+00 | 1.4062E+00 | -1.8085E-09 |
| 7 | 0 | 1.1183E-01 | 7.2768E-02 | -3.1392E-01 | 7.0758E-01 | -7.3955E-01 | 2.8943E-01 | 3.3786E-09 |
| 8 | -9.689 | -3.3992E-02 | -2.3472E-02 | 2.8505E-02 | -1.0816E-02 | 2.1598E-03 | -2.1961E-04 | 8.003E-06 |
| 9 | -89.997 | 4.4171E-02 | -5.8044E-02 | 2.9257E-02 | -9.165E-03 | 1.7804E-03 | -1.936E-04 | 8.8069E-06 |
| 10 | -1.3963 | -3.8242E-03 | -1.3674E-04 | -1.5358E-03 | 1.1265E-05 | 1.1704E-04 | -1.805E-05 | 6.6217E-07 |
| 11 | 0 | -4.5634E-02 | 1.7063E-02 | -5.1959E-03 | 8.1941E-04 | -8.4222E-05 | 7.3868E-06 | -3.379E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 22.82 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
