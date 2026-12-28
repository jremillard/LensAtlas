# Miniature camera lens, 6 elements, 3.86 mm, f/1.69

- lens: US10241305B2/embodiment-4
- source: US10241305B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 1.69
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.86 mm at f/1.69, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.505 | air | stop |
| 2 | 1.605 | 0.632 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.093 | 0.198 | air | asphere |
| 4 | 2.688 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.97 | 0.216 | air | asphere |
| 6 | infinity | 0.064 | air |  |
| 7 | 6.974 | 0.503 | 1.544 / 56 | element 3, asphere |
| 8 | -3.043 | 0.059 | air | asphere |
| 9 | -2.783 | 0.338 | 1.66 / 20.4 | element 4, asphere |
| 10 | -11.006 | 0.341 | air | asphere |
| 11 | 7.67 | 0.572 | 1.66 / 20.4 | element 5, asphere |
| 12 | -2.493 | 0.189 | air | asphere |
| 13 | 40.143 | 0.341 | 1.614 / 26 | element 6, asphere |
| 14 | 1.238 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.67895 | -2.1378E-02 | -5.7378E-03 | 4.8694E-03 | -2.1391E-02 | 1.7658E-02 | -6.8207E-03 | 0 |
| 3 | -13.146 | -7.2919E-02 | 7.9642E-02 | -4.1806E-02 | 3.2104E-02 | -2.8353E-02 | 1.4325E-02 | 0 |
| 4 | -47.582 | -2.8453E-02 | -4.7894E-01 | 1.3007E+00 | -1.5856E+00 | 9.8796E-01 | -2.5707E-01 | 0 |
| 5 | -17.389 | 1.3618E-02 | -3.4709E-01 | 9.2689E-01 | -1.0255E+00 | 5.672E-01 | -1.1929E-01 | 0 |
| 7 | 36.176 | -4.4057E-02 | -1.0316E-01 | -3.4967E-02 | 1.9386E-01 | -2.2649E-01 | 9.4615E-02 | 0 |
| 8 | -2.8913 | 2.1496E-01 | -8.6632E-01 | 1.3123E+00 | -9.7684E-01 | 3.1436E-01 | -2.7511E-02 | 0 |
| 9 | 0.93188 | 1.7773E-01 | -7.7738E-01 | 1.4347E+00 | -1.0595E+00 | 2.0562E-01 | 1.2297E-01 | -5.1565E-02 |
| 10 | -82.917 | -6.5354E-02 | -2.7266E-01 | 6.954E-01 | -7.4522E-01 | 4.5566E-01 | -1.5008E-01 | 2.0155E-02 |
| 11 | 1.3501 | 6.0591E-02 | -2.6699E-01 | 1.6944E-01 | -1.8324E-02 | -3.8167E-02 | 1.8586E-02 | -2.4027E-03 |
| 12 | -18.092 | 1.9586E-01 | -4.0736E-01 | 2.8574E-01 | -1.1443E-01 | 3.0077E-02 | -4.8323E-03 | 3.4705E-04 |
| 13 | -90 | -2.3747E-01 | -3.9418E-02 | 8.014E-02 | -1.542E-02 | -3.3595E-03 | 1.3791E-03 | -1.2142E-04 |
| 14 | -7.7283 | -1.9117E-01 | 1.0814E-01 | -3.9011E-02 | 9.0588E-03 | -1.3704E-03 | 1.2032E-04 | -4.4143E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.81 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
