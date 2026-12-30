# Miniature camera lens, 4 elements, 3.22 mm, f/3

- lens: US8477433B2/example-2
- source: US8477433B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 3
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.22 mm at f/3, with a
half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.089 | air | stop |
| 2 | 1.371850 | 0.464 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.804500 | 0.04 | air | asphere |
| 4 | -8.796800 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.110200 | 0.762 | air | asphere |
| 6 | -55.422200 | 0.862 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.191950 | 0.305 | air | asphere |
| 8 | -3.823900 | 0.33 | 1.530 / 55.8 | element 4, asphere |
| 9 | 1.319140 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.867674 | 6.47311E-02 | -2.00332E-01 | 1.01103E+00 | -2.88516E+00 | 4.77706E+00 | -5.96143E+00 | 2.89704E-01 | 0 | 0 |
| 3 | -5.05133 | 2.03693E-02 | -4.25502E-01 | 9.21331E-01 | -2.46197E+00 | 4.09522E+00 | -8.53466E+00 | 7.24564E-01 | 0 | 0 |
| 4 | 90 | 1.07226E-01 | -5.33186E-01 | 1.68294E+00 | -3.78669E+00 | 3.09984E+00 | -3.65278E+00 | 4.40512E+00 | 0 | 0 |
| 5 | 7.62993 | 1.92016E-01 | -6.47594E-01 | 2.68815E+00 | -5.70332E+00 | 6.33004E+00 | -3.781E+00 | 2.09276E+00 | 0 | 0 |
| 6 | -90 | -9.65199E-02 | 2.38002E-01 | -4.73006E-01 | 5.17934E-01 | -3.42032E-01 | 1.31438E-01 | -2.71254E-02 | 0 | 0 |
| 7 | -3.09269 | -2.93402E-01 | 7.47347E-01 | -1.1247E+00 | 9.59252E-01 | -4.57397E-01 | 1.14914E-01 | -1.18371E-02 | 0 | 0 |
| 8 | -0.22522 | -7.3171E-01 | 1.7604E+00 | -2.75643E+00 | 2.67614E+00 | -1.62984E+00 | 6.25352E-01 | -1.4667E-01 | 1.91964E-02 | -1.0744E-03 |
| 9 | -16.3366 | 1.99368E-02 | -1.50675E-01 | 1.6945E-01 | -1.1021E-01 | 4.44513E-02 | -1.12963E-02 | 1.75778E-03 | -1.53369E-04 | 5.75098E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
