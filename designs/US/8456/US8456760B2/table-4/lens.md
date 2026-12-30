# Miniature camera lens, 3 elements, 2.39 mm, f/2.82

- lens: US8456760B2/table-4
- source: US8456760B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.39
- f_number: 2.82
- half_field_deg: 30.835
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Wcube Co., Ltd. from the patent "Lens system with high resolution, low
chromatic aberration, and long flange back". It has 3 elements and 6 aspheric surfaces. The focal
length is 2.39 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04 behind surface 1, as printed in the patent.
- F-number 2.82 (focal length divided by entrance pupil diameter).
- Half field: 30.835 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.61 | 0.42 | 1.53 / 56.0 | element 1, asphere |
| 2 | 96.38 | 0.46 | air | asphere |
| 3 | -1.09 | 0.72 | 1.53 / 56.0 | element 2, asphere |
| 4 | -0.61 | 0.06 | air | asphere |
| 5 | 3.80 | 0.56 | 1.63 / 23.4 | element 3, asphere |
| 6 | 0.90 | 0.85 | air | asphere |
| 7 | infinity | 0.3 | 1.52 / 58.6 | filter or cover glass |
| 8 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.102 | 1.169E-01 | -1.6129E+00 | 1.48416E+01 | -6.59129E+01 | 1.278967E+02 | -4.59958E+01 |
| 2 | 0 | 1.74E-02 | 3.375E-01 | -5.1044E+00 | 4.63957E+01 | -1.583426E+02 | 2.064591E+02 |
| 3 | -0.3382 | -2.44E-02 | -1.1042E+00 | 3.5916E+00 | -3.2853E+00 | 3.4719E+00 | -7.922E-01 |
| 4 | -1.7801 | -1.036E-01 | -6.091E-01 | 9.24E-01 | 2.456E-01 | -1.7606E+00 | 1.4325E+00 |
| 5 | 0 | -2.91E-01 | 1.27E-02 | 4.628E-01 | -7.876E-01 | 5.803E-01 | -2.131E-01 |
| 6 | -6.8201 | -2.173E-01 | 1.796E-01 | -1.155E-01 | 4.63E-02 | -1.41E-02 | 2.1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39 | mm | 0.00956 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.39 mm) can differ a little from the printed one.
