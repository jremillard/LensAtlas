# Miniature camera lens, 6 elements, 6.19 mm, f/2.2

- lens: US9013807B1/example-3
- source: US9013807B1
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
6.19 mm at f/2.2, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.158 | air | stop |
| 2 | 3.973 | 1.438 | 1.565 / 56.0 | element 1, asphere |
| 3 | -4.544 | 0.05 | air | asphere |
| 4 | 32.850 | 0.28 | 1.650 / 21.4 | element 2, asphere |
| 5 | 5.671 | 0.982 | air | asphere |
| 6 | -1.303 | 0.281 | 1.650 / 21.4 | element 3, asphere |
| 7 | -1.492 | 0.159 | air | asphere |
| 8 | 13.650 | 0.851 | 1.565 / 56.0 | element 4, asphere |
| 9 | -5.506 | 0.204 | air | asphere |
| 10 | -1.988 | 0.484 | 1.650 / 21.4 | element 5, asphere |
| 11 | -2.218 | 0.9 | air | asphere |
| 12 | -73.068 | 0.719 | 1.565 / 56.5 | element 6, asphere |
| 13 | 2.839 | 0.65 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.5777 | 2.1753E-04 | -2.9319E-03 | -2.9469E-03 | 2.0522E-03 | -8.8184E-04 | 1.1522E-04 |
| 3 | 0.22196 | -6.8579E-03 | -6.3896E-03 | 1.115E-03 | 2.1093E-04 | -1.2702E-04 | 5.4616E-06 |
| 4 | 3 | 1.3855E-02 | -5.3866E-03 | 1.8352E-03 | -4.4886E-04 | 1.4151E-04 | -1.9779E-05 |
| 5 | -5.8383 | 1.8232E-02 | 5.3888E-05 | 4.4522E-04 | -3.3313E-04 | 1.2264E-04 | -2.2809E-05 |
| 6 | -2.1927 | 3.4008E-02 | 5.2101E-03 | 9.0423E-05 | 4.2677E-05 | -4.2746E-05 | 0 |
| 7 | -2.2003 | 3.4452E-02 | 2.5815E-03 | -6.5371E-04 | 1.6988E-04 | 1.4445E-05 | 0 |
| 8 | 3 | -1.8105E-02 | 1.0077E-03 | -1.3154E-03 | 1.7696E-04 | -2.5266E-05 | -7.7589E-07 |
| 9 | -20 | -3.3831E-03 | -1.2064E-03 | -1.1147E-04 | 2.2617E-06 | 3.6559E-06 | 0 |
| 10 | -9.5733 | 5.2608E-04 | 2.6938E-04 | 8.0696E-05 | -4.0573E-06 | -1.3351E-06 | 0 |
| 11 | -10.816 | -7.2495E-03 | 2.0069E-03 | -3.4114E-04 | 4.8968E-05 | -3.2403E-06 | 3.5958E-08 |
| 12 | -1 | -2.6303E-02 | 1.5878E-03 | 6.3901E-05 | -4.6176E-06 | -1.2845E-07 | 6.7252E-09 |
| 13 | -12.13 | -9.2037E-03 | 4.573E-04 | -1.9062E-05 | 7.1773E-07 | -4.2842E-08 | 9.7024E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
