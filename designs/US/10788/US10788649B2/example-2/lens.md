# Miniature camera lens, 6 elements, 5.07 mm, f/2.18

- lens: US10788649B2/example-2
- source: US10788649B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 2.18
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.07 mm at f/2.18, with a half field of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.294 | 0.523 | 1.5348 / 55.7 | element 1, asphere |
| 2 | 65.389 | 0.168 | air | stop, asphere |
| 3 | -7.269 | 0.589 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -3.165 | 0.043 | air | asphere |
| 5 | 12.656 | 0.282 | 1.6503 / 21.5 | element 3, asphere |
| 6 | 3.098 | 0.799 | air | asphere |
| 7 | 89.212 | 0.381 | 1.6142 / 25.6 | element 4, asphere |
| 8 | -85.067 | 0.377 | air | asphere |
| 9 | 2.152 | 0.647 | 1.5348 / 55.7 | element 5, asphere |
| 10 | 2.518 | 0.48 | air | asphere |
| 11 | -2.909 | 0.605 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -20.173 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.692E-02 | 9.316E-03 | -8.017E-02 | 1.22E-01 | -1.226E-01 | 6.307E-02 | -1.235E-02 |
| 2 | 0 | -3.01E-02 | -1.722E-02 | -4.431E-03 | 2.087E-02 | -2.03E-02 | 1.343E-02 | -3.668E-03 |
| 3 | 0 | 3.456E-02 | -1.087E-02 | 9.471E-03 | 1.704E-03 | 1.842E-02 | -1.623E-02 | 3.47E-03 |
| 4 | 0 | 5.285E-02 | -8.893E-02 | 1.021E-01 | -9.374E-02 | 5.507E-02 | -1.598E-02 | 1.632E-03 |
| 5 | 0 | -1.652E-01 | 5.051E-02 | -3.245E-02 | 3.253E-02 | -1.103E-02 | 1.493E-03 | -9.939E-05 |
| 6 | 0 | -1.851E-01 | 1.116E-01 | -7.913E-02 | 5.353E-02 | -1.749E-02 | 7.893E-04 | 6.998E-04 |
| 7 | 0 | -1.136E-02 | -3.66E-02 | 7.062E-02 | -8.119E-02 | 3.936E-02 | -9.096E-03 | 5.715E-04 |
| 8 | 0 | -1.366E-01 | 1.25E-01 | -7.186E-02 | 8.515E-03 | 9.79E-03 | -5.874E-03 | 1.091E-03 |
| 9 | 0 | -2.5E-01 | 9.359E-02 | -4.967E-02 | 2.134E-02 | -7.284E-03 | 1.113E-03 | -5.552E-06 |
| 10 | 0 | -1.484E-01 | 2.914E-02 | -5.57E-03 | 3.415E-04 | 1.494E-04 | -2.686E-05 | 9.678E-07 |
| 11 | 0 | -2.392E-02 | 6.575E-03 | 1.564E-04 | 8.575E-05 | -3.812E-05 | 3.225E-06 | -4.24E-08 |
| 12 | 0 | -2.156E-02 | 7.804E-03 | -1.431E-03 | 6.737E-05 | 8.209E-06 | -1.059E-06 | 3.564E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.433 | mm | 0.0355 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.98 | mm | 0.0798 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.382 | mm | 0.0511 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 70.954 | mm | 0.568 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.156 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.435 | mm | 0.0515 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
