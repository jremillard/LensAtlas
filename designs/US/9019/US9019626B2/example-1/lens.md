# Miniature camera lens, 6 elements, 4.33 mm, f/2.2

- lens: US9019626B2/example-1
- source: US9019626B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.33 mm at f/2.2, with a half field
of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.316 | air | stop |
| 2 | 1.557 | 0.573 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.490 | 0.05 | air | asphere |
| 4 | 27.832 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.118 | 0.504 | air | asphere |
| 6 | 12.838 | 0.243 | 1.544 / 55.9 | element 3, asphere |
| 7 | -59.099 | 0.311 | air | asphere |
| 8 | -1.281 | 0.515 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.101 | 0.07 | air | asphere |
| 10 | -74.465 | 0.289 | 1.639 / 23.5 | element 5, asphere |
| 11 | 8.415 | 0.07 | air | asphere |
| 12 | 3.525 | 0.852 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.918 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.93272 | -3.9869E-02 | 5.1337E-02 | -2.1676E-01 | 2.6458E-01 | -1.6567E-01 | -6.0752E-03 | 0 |
| 3 | -5.327 | -1.4031E-01 | 3.8775E-02 | 2.2345E-01 | -4.5296E-01 | 3.2085E-01 | -8.4438E-02 | 0 |
| 4 | -1 | -1.6073E-01 | 1.8381E-01 | 2.0253E-01 | -6.5445E-01 | 6.5152E-01 | -2.0658E-01 | 0 |
| 5 | 0.49301 | -3.2046E-02 | 1.1053E-01 | 2.1538E-01 | -6.6411E-01 | 7.5688E-01 | -2.5156E-01 | 0 |
| 6 | -1 | -1.2134E-01 | -3.0255E-01 | 9.0921E-01 | -2.0145E+00 | 2.0337E+00 | -7.0667E-01 | 1.5012E-02 |
| 7 | 1 | -4.7016E-02 | -2.2807E-01 | 5.9006E-01 | -1.0313E+00 | 9.2931E-01 | -3.5019E-01 | 3.9849E-02 |
| 8 | -4.4832 | -1.2625E-01 | 2.113E-01 | -8.6695E-02 | 1.8006E-02 | -9.0861E-03 | 2.4233E-03 | 0 |
| 9 | -1.3152 | -4.3552E-02 | 2.0279E-01 | -3.8363E-01 | 4.3982E-01 | -2.5156E-01 | 6.8256E-02 | -7.0175E-03 |
| 10 | -0.99997 | -1.6292E-02 | -5.6972E-02 | 1.9967E-02 | -2.4518E-03 | 1.2728E-04 | 2.9457E-05 | 0 |
| 11 | -15.351 | -5.2171E-02 | -4.3345E-02 | 2.7415E-02 | -8.5818E-03 | 2.4376E-03 | -4.5205E-04 | 3.2433E-05 |
| 12 | -72.176 | -7.2027E-02 | -3.1041E-02 | 3.0443E-02 | -8.3737E-03 | 1.0403E-03 | -5.2446E-05 | 2.9656E-07 |
| 13 | -11.097 | -5.57E-02 | 1.3864E-02 | -1.7188E-03 | -3.0286E-04 | 1.3307E-04 | -1.7358E-05 | 8.0744E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
