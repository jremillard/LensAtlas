# Wide-angle lens, 5 elements, 2.74 mm, f/2.7

- lens: US8792185B2/example-11
- source: US8792185B2
- example: Example 11, TABLE-US-00031 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.7
- half_field_deg: 49.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.74 mm at f/2.7, with a half field of 49.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.7 (focal length divided by entrance pupil diameter).
- Half field: 49.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.228 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.559 | 3.875 | air | asphere |
| 3 | 2.156 | 0.932 | 1.566 / 61.1 | element 2, asphere |
| 4 | -75.131 | 0.666 | air | asphere |
| 5 | infinity | 0.762 | air | stop |
| 6 | -88.042 | 0.456 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.731 | 0.088 | air | asphere |
| 8 | 6.055 | 1.701 | 1.566 / 61.1 | element 4, asphere |
| 9 | -1.681 | 0.143 | air | asphere |
| 10 | 1.924 | 0.4 | 1.634 / 23.8 | element 5, asphere |
| 11 | 1.195 | 1.2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.801 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | -1.6399E-04 | 2.8983E-06 | 0 | 0 | 0 | 0 |
| 2 | -0.44314 | -8.4978E-04 | -1.4491E-05 | -2.4403E-05 | 0 | 0 | 0 |
| 3 | -0.19539 | 1.0556E-05 | -1.7607E-04 | -3.3996E-04 | 2.4571E-05 | 0 | 0 |
| 4 | -99 | 3.7847E-03 | -3.1285E-03 | 1.0537E-03 | -1.3357E-04 | 0 | 0 |
| 6 | -25.021 | -1.2507E-01 | 6.0296E-02 | -9.3766E-02 | 8.3089E-02 | -3.2483E-02 | -2.4127E-05 |
| 7 | -19.144 | 9.9685E-03 | -3.1849E-02 | 2.4139E-02 | -8.3672E-03 | 1.0308E-03 | 0 |
| 8 | 10.577 | 4.4361E-03 | -8.8201E-03 | 2.7761E-03 | -8.474E-04 | 5.4108E-05 | 0 |
| 9 | -2.2918 | 6.823E-03 | -1.5492E-02 | 5.6772E-03 | -3.9412E-04 | -2.787E-04 | 5.0865E-05 |
| 10 | -7.2102 | -3.1197E-02 | -4.1199E-04 | 3.0557E-03 | -8.8151E-04 | 7.9434E-05 | 0 |
| 11 | -3.9758 | -4.3385E-02 | 1.0823E-02 | -1.5272E-03 | 9.0118E-05 | 1.5168E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.0146 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
