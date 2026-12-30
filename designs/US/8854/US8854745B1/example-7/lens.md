# Miniature camera lens, 6 elements, 4.24 mm, f/1.87

- lens: US8854745B1/example-7
- source: US8854745B1
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 1.87
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.24 mm at f/1.87, with a half field of
36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.87 (focal length divided by entrance pupil diameter).
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.359 | air | stop |
| 2 | 1.839 | 0.626 | 1.544 / 55.9 | element 1, asphere |
| 3 | -95.809 | 0.043 | air | asphere |
| 4 | 3.701 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.727 | 0.32 | air | asphere |
| 6 | infinity | 0.054 | air |  |
| 7 | 7.290 | 0.547 | 1.514 / 56.8 | element 3, asphere |
| 8 | 9.868 | 0.229 | air | asphere |
| 9 | 14.286 | 0.454 | 1.514 / 56.8 | element 4, asphere |
| 10 | -2.107 | 0.198 | air | asphere |
| 11 | -1.083 | 0.31 | 1.607 / 26.6 | element 5, asphere |
| 12 | -1.195 | 0.403 | air | asphere |
| 13 | -80.092 | 0.764 | 1.514 / 56.8 | element 6, asphere |
| 14 | 1.760 | 0.5 | air | asphere |
| 15 | infinity | 0.4 | 1.517 / 64.2 | filter or cover glass |
| 16 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18799 | -2.8242E-03 | 4.1224E-04 | 1.1514E-02 | -2.9908E-02 | 3.0094E-02 | -1.0752E-02 | 0 |
| 3 | -20 | 1.367E-02 | 1.7946E-02 | -2.6215E-02 | 3.0295E-02 | -2.6347E-02 | 6.0684E-03 | 0 |
| 4 | -20 | -4.3971E-02 | 1.1583E-01 | -1.4482E-01 | 1.2699E-01 | -8.4755E-02 | 2.2368E-02 | 0 |
| 5 | -4.0105 | -1.049E-02 | 9.0113E-02 | -6.0696E-02 | 3.6166E-02 | -2.4152E-02 | 9.7784E-03 | 0 |
| 7 | 3 | -5.9274E-02 | 4.7863E-02 | -8.4196E-02 | 9.3969E-02 | -5.7412E-02 | 1.7309E-02 | 0 |
| 8 | 2.2404 | -7.731E-02 | 2.066E-02 | -7.8424E-02 | 6.0698E-02 | -3.5529E-02 | 9.4313E-03 | 0 |
| 9 | -1 | -8.3807E-02 | 1.349E-02 | -5.014E-02 | -1.4518E-02 | 2.7016E-02 | -9.7931E-03 | 2.0186E-03 |
| 10 | -10.742 | -1.0834E-01 | 9.7574E-03 | 4.9744E-02 | -5.7095E-02 | 3.2623E-02 | -8.3539E-03 | 8.7125E-04 |
| 11 | -2.9847 | 1.7139E-01 | -2.966E-01 | 3.5841E-01 | -2.2397E-01 | 6.7967E-02 | -8.2808E-03 | 1.0352E-04 |
| 12 | -3.1696 | 1.5589E-01 | -1.9761E-01 | 1.7837E-01 | -9.756E-02 | 3.0814E-02 | -5.1144E-03 | 3.3998E-04 |
| 13 | -19.957 | -5.9669E-02 | -5.1318E-02 | 4.9305E-02 | -1.9383E-02 | 4.5306E-03 | -5.9342E-04 | 3.2672E-05 |
| 14 | -7.7137 | -3.7079E-02 | 3.4803E-03 | 1.2149E-03 | -6.783E-04 | 1.3949E-04 | -1.4353E-05 | 6.1705E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
