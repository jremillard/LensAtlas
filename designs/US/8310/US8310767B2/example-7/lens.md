# Miniature camera lens, 6 elements, 4.62 mm, f/2.8

- lens: US8310767B2/example-7
- source: US8310767B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.62 mm at f/2.8, with a
half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.188 | air | stop |
| 2 | 1.800353 | 0.868 | 1.535 / 56.3 | element 1, asphere |
| 3 | -7.765433 | 0.098 | air | asphere |
| 4 | -9.877914 | 0.256 | 1.633 / 23.4 | element 2, asphere |
| 5 | 3.460516 | 0.08 | air | asphere |
| 6 | 6.785473 | 0.318 | 1.535 / 56.3 | element 3, asphere |
| 7 | 11.373524 | 0.499 | air | asphere |
| 8 | 14.753545 | 0.326 | 1.530 / 55.8 | element 4, asphere |
| 9 | 20.080348 | 0.192 | air | asphere |
| 10 | -2.713527 | 0.813 | 1.583 / 30.2 | element 5, asphere |
| 11 | -1.090981 | 0.384 | air | asphere |
| 12 | -4.820665 | 0.381 | 1.530 / 55.8 | element 6, asphere |
| 13 | 1.643180 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.87635 | 2.05995E-01 | -1.96195E-01 | 2.19875E-01 | -1.76655E-01 | 7.25033E-02 | 1.93584E-03 |
| 3 | -1 | 3.20593E-02 | -1.35654E-02 | -9.21889E-02 | 1.58588E-01 | -2.60797E-01 | 1.4366E-01 |
| 4 | 0 | -2.56828E-02 | -9.23026E-02 | 3.02357E-01 | -9.3619E-01 | 1.20853E+00 | -6.10749E-01 |
| 5 | 9.376 | -8.37171E-02 | -6.22354E-03 | 1.20731E-01 | -3.40311E-01 | 4.13416E-01 | -2.18416E-01 |
| 6 | -22.9638 | 2.00084E-02 | 4.77555E-02 | 5.39392E-02 | -3.79585E-02 | -1.09903E-02 | 0 |
| 7 | -90 | 5.59746E-03 | 2.25417E-02 | 1.5873E-02 | 2.05079E-03 | -7.57434E-03 | 0 |
| 8 | 0 | -1.38324E-01 | -1.78541E-01 | 3.34573E-01 | -4.23081E-01 | 1.72894E-01 | 0 |
| 9 | 0 | -8.24612E-02 | -1.40821E-01 | 1.19029E-01 | -6.48582E-02 | 1.84142E-02 | 0 |
| 10 | 3.38423 | 4.32162E-02 | 1.72458E-02 | -2.16545E-01 | 3.14339E-01 | -1.6716E-01 | 3.21504E-02 |
| 11 | -3.95812 | -1.1532E-01 | 1.13247E-01 | -1.15218E-01 | 6.76098E-02 | -1.75127E-02 | 1.42687E-03 |
| 12 | 1.31936 | -1.97175E-02 | -3.06311E-02 | 1.21401E-02 | -7.35884E-04 | -2.01747E-04 | 2.49989E-05 |
| 13 | -9.0632 | -6.31362E-02 | 1.73972E-02 | -6.37649E-03 | 1.50506E-03 | -2.02279E-04 | 1.16965E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
