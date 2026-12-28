# Miniature camera lens, 6 elements, 5.943 mm, f/1.91

- lens: US11835688B2/table-1
- source: US11835688B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.943
- f_number: 1.91
- half_field_deg: 41.14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.943 mm at f/1.91, with a half field
of 41.14 degrees.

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
- Half field: 41.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.513 | air | stop in the patent, stop |
| 2 | 2.339 | 0.824 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 9.768 | 0.146 | air | 2 in the patent, asphere |
| 4 | 8.149 | 0.455 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.093 | 0.375 | air | 4 in the patent, asphere |
| 6 | 19.4 | 0.423 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 38.592 | 0.393 | air | 6 in the patent, asphere |
| 8 | 12.612 | 0.441 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | 8.861 | 0.588 | air | 8 in the patent, asphere |
| 10 | 3.947 | 0.809 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -479.226 | 0.637 | air | 10 in the patent, asphere |
| 12 | 8.974 | 0.734 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 2.093 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.653 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73194 | 5.2038E-03 | 3.5208E-03 | -7.7363E-03 | 1.0159E-02 | -8.6383E-03 | 4.5121E-03 | -1.4619E-03 |
| 3 | -30.406 | -2.5413E-02 | 1.0519E-02 | 2.6358E-03 | -1.1274E-02 | 1.185E-02 | -7.4927E-03 | 2.8814E-03 |
| 4 | 17.963 | -4.0616E-02 | 1.8924E-02 | 1.2871E-02 | -3.3369E-02 | 3.701E-02 | -2.5441E-02 | 1.0965E-02 |
| 5 | 0.3627 | -1.6219E-02 | 1.5569E-02 | 1.1105E-02 | -3.7781E-02 | 6.7999E-02 | -7.5278E-02 | 4.9542E-02 |
| 6 | -53.862 | -3.5876E-02 | 3.1454E-02 | -9.2857E-02 | 1.7051E-01 | -2.0644E-01 | 1.5666E-01 | -7.0198E-02 |
| 7 | 58.05 | -4.1839E-02 | 3.7651E-03 | 3.9753E-02 | -1.076E-01 | 1.3542E-01 | -9.9656E-02 | 4.3457E-02 |
| 8 | -59.373 | -7.6349E-02 | 3.7061E-03 | 4.5664E-02 | -6.6363E-02 | 5.0403E-02 | -2.3182E-02 | 6.4926E-03 |
| 9 | 13.398 | -9.2011E-02 | 1.9172E-02 | 3.184E-03 | -5.6308E-03 | 2.2667E-03 | -2.2783E-04 | -6.6033E-05 |
| 10 | 0.093495 | -1.0886E-02 | -9.3205E-03 | 4.7686E-03 | -1.6569E-03 | 3.3583E-04 | -3.8799E-05 | 2.5498E-06 |
| 11 | 55.528 | 1.387E-02 | -7.8226E-03 | 2.5775E-03 | -7.1655E-04 | 1.3412E-04 | -1.5441E-05 | 1.05E-06 |
| 12 | -12.06 | -9.9774E-02 | 2.1112E-02 | -1.3973E-03 | -1.2803E-04 | 3.2316E-05 | -2.7994E-06 | 1.2904E-07 |
| 13 | -6.8557 | -4.1543E-02 | 8.5646E-03 | -1.2409E-03 | 1.2879E-04 | -9.5216E-06 | 4.7052E-07 | -1.398E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.662E-04 | -2.1737E-05 |
| 3 | -6.2305E-04 | 5.7755E-05 |
| 4 | -2.7061E-03 | 2.9162E-04 |
| 5 | -1.7682E-02 | 2.6562E-03 |
| 6 | 1.6268E-02 | -1.3552E-03 |
| 7 | -1.0429E-02 | 1.0671E-03 |
| 8 | -1.0208E-03 | 6.8707E-05 |
| 9 | 1.7613E-05 | -1.1808E-06 |
| 10 | -8.9228E-08 | 1.2939E-09 |
| 11 | -3.8721E-08 | 5.973E-10 |
| 12 | -3.1615E-09 | 3.2529E-11 |
| 13 | 2.1188E-10 | -1.1099E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.943 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.14 deg | 5.264 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
