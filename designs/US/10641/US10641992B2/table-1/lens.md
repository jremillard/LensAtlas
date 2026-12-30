# Miniature camera lens, 7 elements, 4.204 mm, f/1.78

- lens: US10641992B2/table-1
- source: US10641992B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.204
- f_number: 1.78
- half_field_deg: 39.485
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.204 mm at f/1.78, with a half field of
39.485 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.439 behind surface 1, as printed in the patent.
- F-number 1.78 (focal length divided by entrance pupil diameter).
- Half field: 39.485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.888 | 0.597 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.873 | 0.081 | air | asphere |
| 3 | 2.788 | 0.256 | 1.7727 / 20.70 | element 2, asphere |
| 4 | 2.165 | 0.524 | air | asphere |
| 5 | -85.068 | 0.361 | 1.5441 / 56.12 | element 3, asphere |
| 6 | 18.652 | 0.03 | air | asphere |
| 7 | 4.735 | 0.3 | 1.8012 / 30.71 | element 4, asphere |
| 8 | 6.787 | 0.321 | air | asphere |
| 9 | -7.080 | 0.852 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.307 | 0.032 | air | asphere |
| 11 | -30.663 | 0.398 | 1.5855 / 29.91 | element 6, asphere |
| 12 | 13.027 | 0.455 | air | asphere |
| 13 | -7.821 | 0.349 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 2.001 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1078 | 6.3063E-03 | 1.1402E-02 | -8.3356E-03 | 5.6202E-03 | 1.1671E-03 | -2.2435E-03 | 9.8555E-04 |
| 2 | -246.0383 | -2.4676E-02 | 4.3406E-02 | -1.281E-02 | -7.7013E-03 | 3.3199E-03 | 3.5587E-03 | -1.7611E-03 |
| 3 | -33.1179 | -2.6121E-02 | 2.6747E-02 | 1.004E-02 | -1.868E-02 | -1.082E-03 | 1.1167E-02 | -4.9503E-03 |
| 4 | -10.3084 | 1.7493E-02 | 2.2866E-02 | 4.7757E-03 | -7.3084E-03 | 2.8145E-03 | 1.4199E-03 | 8.1685E-04 |
| 5 | -228.9197 | -4.6764E-03 | -5.1409E-02 | -4.1808E-03 | 2.0405E-02 | -6.8281E-03 | -2.4644E-02 | 1.5112E-02 |
| 6 | -214.4519 | -8.1029E-02 | -2.7488E-02 | 7.1542E-03 | -2.5832E-03 | -1.56E-03 | 6.3675E-04 | 1.6097E-04 |
| 7 | -73.2785 | -9.4913E-02 | -8.8859E-03 | 4.6845E-03 | 4.5908E-03 | 1.0955E-03 | -3.447E-04 | -5.4633E-04 |
| 8 | -115.4739 | -7.3602E-02 | -6.0568E-03 | 4.1035E-03 | 1.4956E-03 | -9.3694E-05 | -1.1519E-04 | -6.244E-05 |
| 9 | -4.3814 | -4.0309E-02 | -2.8499E-02 | -3.9709E-03 | 5.9779E-03 | 1.6723E-03 | -3.9771E-04 | -1.24E-04 |
| 10 | -2.2628 | -4.5639E-02 | -8.0644E-04 | -1.5164E-03 | 9.5187E-04 | 4.9905E-04 | 9.2572E-05 | -5.5701E-05 |
| 11 | 229.8218 | -4.7424E-02 | 1.0506E-02 | 7.9537E-05 | -1.3655E-03 | 1.0804E-04 | 2.3326E-05 | 1.3278E-06 |
| 12 | -71.4056 | -9.0897E-04 | -4.5644E-03 | 2.042E-04 | 4.9429E-05 | 2.6967E-06 | -1.0234E-07 | -7.5576E-08 |
| 13 | 5.0157 | -1.4736E-02 | 3.3678E-03 | 1.2506E-05 | -1.8037E-05 | -4.0277E-07 | 7.0534E-08 | 2.0538E-09 |
| 14 | -8.7881 | -3.3506E-02 | 4.9808E-03 | -5.5969E-04 | 2.5486E-05 | 6.3059E-07 | -1.1893E-08 | -5.2663E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.204 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.485 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
