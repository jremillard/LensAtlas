# Miniature camera lens, 5 elements, 2.54 mm, f/2.14

- lens: US10088652B2/table-13
- source: US10088652B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.54
- f_number: 2.14
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens and imaging
apparatus including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 2.54
mm at f/2.14, with a half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.544 | 0.19 | 1.547 / 56 | element 1, asphere |
| 2 | 1.434 | 0.048 | air | asphere |
| 3 | 1.526 | 0.347 | 1.547 / 56 | element 2, stop, asphere |
| 4 | -6.179 | 0.042 | air | asphere |
| 5 | 8.42 | 0.275 | 1.658 / 21.5 | element 3, asphere |
| 6 | 2.532 | 0.491 | air | asphere |
| 7 | -2.238 | 0.528 | 1.547 / 56 | element 4, asphere |
| 8 | -0.889 | 0.134 | air | asphere |
| 9 | 1.838 | 0.463 | 1.538 / 56 | element 5, asphere |
| 10 | 0.731 | 0.418 | air | asphere |
| 11 | infinity | 0.11 | 1.519 / 64.2 |  |
| 12 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.108 | 2.48E-02 | 1.14E-01 | -8.245E-01 | 1.722E+00 | -1.183E+00 | 4.579E-01 | -9.526E-01 |
| 2 | -14.38 | -2.415E-01 | 6.029E-01 | -1.191E+00 | 3.792E+00 | -7.245E+00 | 1.063E+01 | -4.112E+00 |
| 3 | -17.81 | -1.073E-01 | 2.316E-01 | -4.901E-01 | 1.535E+00 | -7.638E+00 | 1.572E+01 | -7.372E+00 |
| 4 | -27.45 | -2.034E-01 | 4.837E-01 | -6.133E+00 | 2.033E+01 | -3.178E+01 | 2.604E+01 | -1.074E+01 |
| 5 | 95.28 | -5.836E-02 | 4.141E-01 | -6.66E+00 | 2.298E+01 | -3.415E+01 | 2.864E+01 | -1.394E+01 |
| 6 | 4.653 | 9.485E-02 | -2.672E-01 | -5.952E-01 | 1.462E+00 | 1.949E+00 | -5.892E+00 | 3.536E+00 |
| 7 | 2.455 | 1.758E-01 | -5.97E-01 | 9.888E-01 | -8.136E-01 | 6.84E-02 | -2.42E-02 | 1.511E-01 |
| 8 | -0.4818 | 2.256E-01 | -2.677E-01 | 3.292E-01 | -8.714E-02 | -5.897E-02 | 5.463E-02 | 3.848E-02 |
| 9 | -6.073 | -4.663E-01 | 4.009E-01 | -2.141E-01 | 8.811E-02 | -2.492E-02 | 3.718E-03 | -1.385E-04 |
| 10 | -4.147 | -2.074E-01 | 1.47E-01 | -7.329E-02 | 2.285E-02 | -4.507E-03 | 5.826E-04 | -4.204E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.64E-01 | 1.155E-08 |
| 2 | -1.828E-01 | 0 |
| 3 | -1.319E-01 | 0 |
| 4 | 1.787E-01 | 0 |
| 5 | -1.106E-01 | 0 |
| 6 | 2.419E-02 | 0 |
| 7 | 3.301E-01 | -4.377E-01 |
| 8 | 8.691E-03 | -2.791E-02 |
| 9 | -8.579E-06 | -1.794E-06 |
| 10 | -1.015E-06 | 3.881E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -98.78 | mm | 0.79 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.64 | mm | 0.0211 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -94.5321): element 1 is weak (radii 1.544/1.434);
  rounding of radii alone spans f1 = -89 to -101.
