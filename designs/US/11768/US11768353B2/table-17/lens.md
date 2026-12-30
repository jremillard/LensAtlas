# Miniature camera lens, 4 elements, 2.78 mm

- lens: US11768353B2/table-17
- source: US11768353B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.78
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.78 mm, with a half field of 40.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.0772 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7085 | 0.7213 | 1.55 / 56.1 | element 1, asphere |
| 2 | -163.9002 | 0.2936 | air | asphere |
| 3 | 6.8189 | 0.2403 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.4588 | 0.2445 | air | asphere |
| 5 | -30.8540 | 0.8105 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.6427 | 0.0324 | air | asphere |
| 7 | -19.7552 | 0.4141 | 1.55 / 56.1 | element 4, asphere |
| 8 | 0.6737 | 0.5177 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.3457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2105 | -6.6921E-02 | 6.3813E-01 | -9.9791E+00 | 8.5905E+01 | -4.6028E+02 | 1.5311E+03 | -3.0634E+03 | 3.367E+03 | -1.5604E+03 |
| 2 | 0 | -2.3543E-01 | 9.4381E-01 | -9.5304E+00 | 6.1172E+01 | -2.5154E+02 | 6.4956E+02 | -1.0101E+03 | 8.6108E+02 | -3.0842E+02 |
| 3 | -94.7702 | -6.6448E-01 | 2.3862E+00 | -7.9452E+00 | 1.6471E+00 | 9.9158E+01 | -3.9398E+02 | 7.3341E+02 | -6.9439E+02 | 2.6833E+02 |
| 4 | 4.6208 | -7.7751E-01 | 3.1039E+00 | -1.1979E+01 | 3.3028E+01 | -6.4516E+01 | 9.2443E+01 | -9.4197E+01 | 6.0727E+01 | -1.8298E+01 |
| 5 | -99 | -3.0809E-01 | 7.6278E-01 | -2.1661E+00 | 5.2389E+00 | -8.9415E+00 | 5.2523E+00 | 7.683E+00 | -1.3017E+01 | 5.3273E+00 |
| 6 | -1.0642 | 8.7775E-01 | -3.6403E+00 | 1.3432E+01 | -3.5937E+01 | 6.472E+01 | -7.5708E+01 | 5.474E+01 | -2.207E+01 | 3.7753E+00 |
| 7 | -99 | -4.5633E-01 | 7.8681E-01 | -9.2554E-01 | 5.7557E-01 | -5.0238E-02 | -1.488E-01 | 8.9852E-02 | -2.1709E-02 | 1.9974E-03 |
| 8 | -5.6143 | -2.6226E-01 | 3.4326E-01 | -3.4449E-01 | 2.3088E-01 | -1.0165E-01 | 2.8748E-02 | -4.957E-03 | 4.6409E-04 | -1.7437E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0315 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.783 mm and the rays meet; with the printed ones it is
  2.755 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Field: the patent also prints the image height 2.42 mm.
