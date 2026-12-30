# Miniature camera lens, 4 elements, 3.66 mm, f/2.8

- lens: US8817386B2/example-8
- source: US8817386B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.66 mm at f/2.8, with a half field
of 34 degrees.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop |
| 2 | 1.261570 | 0.417 | 1.566 / 61.1 | element 1, asphere |
| 3 | 7.124900 | 0.146 | air | asphere |
| 4 | -81.300800 | 0.242 | 1.650 / 21.4 | element 2, asphere |
| 5 | 4.332900 | 0.462 | air | asphere |
| 6 | -1.809990 | 0.554 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.739790 | 0.809 | air | asphere |
| 8 | 1.762250 | 0.67 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.208980 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.55907 | 2.89161E-01 | -1.82554E-01 | 5.86643E-03 | 4.69049E-01 | -2.55303E-01 | -2.07177E+00 | 2.28039E+00 |
| 3 | -1 | -6.85562E-02 | 4.01202E-02 | -4.02202E-01 | 1.43853E+00 | -2.68521E+00 | 4.05563E-02 | 2.52437E+00 |
| 4 | -1 | -4.01524E-02 | 5.91822E-02 | 6.81259E-01 | -3.39246E+00 | 8.84128E+00 | -1.33944E+01 | 9.103E+00 |
| 5 | -10 | 8.38326E-02 | 1.46912E-01 | -3.77038E-02 | 1.42766E+00 | -5.45341E+00 | 8.53601E+00 | -3.94755E+00 |
| 6 | -0.336938 | -2.58709E-01 | 4.9162E-02 | -3.11022E-01 | 1.10153E-01 | -2.16266E-01 | 8.8375E-01 | -1.51003E+00 |
| 7 | -0.380114 | -2.27432E-01 | 0 | -5.23115E-01 | 0 | -3.0535E-01 | 9.13509E-04 | 4.85489E-02 |
| 8 | -8.60869 | -1.41133E-01 | 0 | 7.34396E-03 | 0 | 1.23228E-03 | -7.66144E-05 | 0 |
| 9 | -3.78246 | -1.25182E-01 | 0 | -2.55046E-02 | 0 | -9.02223E-04 | 5.40134E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 3.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
