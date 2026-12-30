# Miniature camera lens, 6 elements, 3.78 mm, f/1.85

- lens: US9013807B1/example-11
- source: US9013807B1
- example: Example 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 1.85
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.78 mm at f/1.85, with a half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 2.458 | 0.641 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.371 | 0.103 | air | asphere |
| 4 | -22.507 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.716 | 0.449 | air | asphere |
| 6 | 3.852 | 0.5 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.483 | 0.555 | air | asphere |
| 8 | -3.101 | 0.697 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.127 | 0.12 | air | asphere |
| 10 | 2.387 | 0.28 | 1.607 / 26.6 | element 5, asphere |
| 11 | 2.025 | 0.1 | air | asphere |
| 12 | 2.122 | 0.28 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.942 | 0.8 | air | asphere |
| 14 | infinity | 0.28 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.57264 | -1.1516E-02 | -1.6148E-02 | 3.9742E-04 | -1.2864E-02 | 6.1911E-03 | -4.4756E-03 |
| 3 | -20 | 2.3769E-02 | -6.2081E-02 | 1.9338E-02 | -1.2543E-02 | 4.7029E-03 | -1.9432E-03 |
| 4 | -20 | 4.0751E-02 | -1.7448E-02 | 1.4838E-02 | -2.3645E-02 | 1.9616E-02 | -4.806E-03 |
| 5 | -13.379 | 3.5043E-02 | 4.974E-03 | 1.2545E-02 | -2.374E-02 | 1.5811E-02 | -3.4066E-03 |
| 6 | 2.1967 | -6.5687E-02 | -1.5092E-02 | 1.7176E-02 | -1.5055E-02 | 4.8742E-03 | 0 |
| 7 | 3 | -2.0711E-02 | -2.5976E-02 | 7.5398E-03 | -3.5202E-03 | 6.2696E-05 | 0 |
| 8 | -13.766 | -1.8028E-02 | 4.3557E-03 | -2.0298E-02 | 1.3296E-02 | -4.7249E-03 | 5.5041E-04 |
| 9 | -2.8151 | -2.7756E-02 | -1.9219E-03 | -1.3036E-03 | -3.0543E-05 | 4.0973E-04 | 0 |
| 10 | -14.362 | -1.2626E-02 | -1.085E-02 | 6.9276E-04 | -9.2504E-05 | 2.3287E-05 | 0 |
| 11 | -4.0159 | -4.0923E-02 | 1.4814E-02 | -1.0949E-02 | 3.2748E-03 | -4.4348E-04 | 2.1094E-05 |
| 12 | -1 | -9.9511E-02 | 1.4294E-02 | 8.7548E-04 | -3.0421E-04 | -8.1816E-06 | 2.9742E-06 |
| 13 | -3.8487 | -5.2585E-02 | 1.0067E-02 | -5.6669E-04 | 2.5118E-06 | -7.2109E-06 | 7.2296E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
