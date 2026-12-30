# Miniature camera lens, 4 elements, 4.28 mm, f/2.45

- lens: US8531780B2/example-1
- source: US8531780B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.28 mm at f/2.45, with a
half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.45 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.16370 | 0.992 | 1.530 / 55.8 | element 1, asphere |
| 2 | 1.13075 | 4.145 | air | asphere |
| 3 | 2.66454 | 1.005 | 1.530 / 55.8 | element 2, asphere |
| 4 | -6.77140 | 0.093 | air | asphere |
| 5 | infinity | 0.782 | air | stop |
| 6 | 17.47180 | 0.317 | 1.632 / 23.4 | element 3, asphere |
| 7 | 2.20270 | 0.16 | air | asphere |
| 8 | 8.27920 | 0.807 | 1.530 / 55.8 | element 4, asphere |
| 9 | -3.01330 | 3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 0.603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.43102 | 1.74779E-02 | -3.02481E-03 | 1.81707E-04 | -4.60041E-06 | 3.81796E-09 | 0 | 0 |
| 2 | -1.09749 | 2.95326E-02 | 3.68437E-04 | -2.14703E-03 | 6.86435E-04 | -1.19256E-04 | 7.34067E-06 | 0 |
| 3 | -1.25703 | 1.2017E-02 | 2.00949E-03 | -5.75803E-04 | 9.87197E-04 | -6.72827E-04 | 2.4422E-04 | -3.06762E-05 |
| 4 | -0.392373 | 4.81412E-03 | 4.97586E-03 | -2.95555E-03 | 1.15838E-03 | -5.32378E-05 | -6.5362E-05 | 1.09514E-05 |
| 6 | -1 | -1.56046E-01 | 1.05709E-01 | -5.01661E-02 | 1.87024E-02 | -9.97343E-03 | 4.66106E-03 | -9.38111E-04 |
| 7 | -9.8442 | -7.41998E-02 | 4.19767E-02 | -1.34813E-03 | -5.93645E-03 | 2.02829E-03 | -3.64834E-05 | -7.14048E-05 |
| 8 | -1 | -5.83217E-03 | -1.48447E-02 | 2.12493E-02 | -6.11528E-03 | -7.05078E-04 | 6.49436E-04 | -9.96671E-05 |
| 9 | -0.745177 | 1.46532E-02 | 6.24519E-03 | -5.11967E-03 | 4.65652E-03 | -2.06127E-03 | 4.75093E-04 | -4.91615E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table gives a focal length of 4.256 mm, 0.6 percent off the printed 4.28 mm. The picture is
  sharp at the printed image plane, so the table is taken as right and the tolerance is wider here.
