# Miniature camera lens, 5 elements, 4.47 mm, f/2.45

- lens: US8736978B2/example-9
- source: US8736978B2
- example: Example 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 2.45
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.47 mm at
f/2.45, with a half field of 33.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.45 (focal length divided by entrance pupil diameter).
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.663 | 0.674 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.277 | -0.008 | air | asphere |
| 3 | infinity | 0.058 | air | stop |
| 4 | -14.260 | 0.3 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.788 | 0.508 | air | asphere |
| 6 | -3.244 | 0.332 | 1.634 / 23.8 | element 3, asphere |
| 7 | -6.291 | 0.255 | air | asphere |
| 8 | -3.154 | 0.96 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.789 | 0.184 | air | asphere |
| 10 | -4.482 | 0.4 | 1.530 / 55.8 | element 5, asphere |
| 11 | 1.183 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 0.811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.2157 | 2.0908E-01 | -1.8221E-01 | 1.4495E-01 | -8.5884E-02 | 2.5244E-02 | -1.4028E-02 |
| 2 | -0 | -1.3926E-02 | 4.7493E-02 | -1.8645E-01 | 2.5841E-01 | -2.0432E-01 | 6.188E-02 |
| 4 | -50 | 2.2828E-02 | -3.2682E-02 | 2.4848E-01 | -6.6268E-01 | 8.4226E-01 | -3.9181E-01 |
| 5 | -23.389 | 2.567E-02 | -5.685E-02 | 1.7988E-01 | -2.8477E-01 | 2.0324E-01 | -3.1277E-02 |
| 6 | -23.104 | -2.7698E-01 | -1.3732E-01 | 2.7969E-01 | -3.2845E-01 | 2.247E-01 | 0 |
| 7 | -0.50407 | -1.1223E-01 | -8.3955E-02 | 1.2617E-01 | -2.851E-02 | 1.0176E-02 | 0 |
| 8 | 3.9702 | -1.9047E-03 | 6.9341E-02 | -1.6237E-01 | 1.9591E-01 | -1.0404E-01 | 2.1198E-02 |
| 9 | -3.5395 | -1.2808E-01 | 1.2266E-01 | -9.6383E-02 | 4.4485E-02 | -9.5436E-03 | 5.382E-04 |
| 10 | -109.54 | -2.0401E-02 | -2.1899E-02 | 8.603E-03 | -7.2193E-04 | -1.1843E-04 | 1.7748E-05 |
| 11 | -9.8912 | -5.7491E-02 | 1.5929E-02 | -4.9956E-03 | 1.0502E-03 | -1.2645E-04 | 6.3873E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
