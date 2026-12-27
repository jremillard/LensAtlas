# Camera lens, 8 elements, 4.53 mm

- lens: US12736776B2/example-4
- source: US12736776B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 8 aspheric surfaces. The focal length is 4.53 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.962 | 0.677 | 1.497 / 81.6 | element 1 |
| 2 | 5.762 | 0.127 | air |  |
| 3 | 7.49 | 0.22 | 1.68 / 18.2 | element 2 |
| 4 | 4.686 | 0.119 | air |  |
| 5 | 6.535 | 0.305 | 1.535 / 55.7 | element 3 |
| 6 | 38.664 | 0.343 | air |  |
| 7 | -44.486 | 0.231 | 1.65 / 21.5 | element 4 |
| 8 | 165.058 | 0.309 | air |  |
| 9 | 5.738 | 0.272 | 1.567 / 37.4 | element 5, asphere |
| 10 | 4.132 | 0.261 | air | asphere |
| 11 | 6.113 | 0.389 | 1.544 / 56 | element 6, asphere |
| 12 | -4.468 | 0.15 | air | asphere |
| 13 | -5.843 | 0.224 | 1.635 / 24 | element 7, asphere |
| 14 | -5.755 | 0.846 | air | asphere |
| 15 | 26.343 | 0.264 | 1.535 / 55.7 | element 8, asphere |
| 16 | 1.659 | 0.25 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | -34.964 | -2.066E-01 | 3.435E-01 | -1.096E+00 | 1.016E+01 | -1.031E+01 | 7.15E+00 | -3.218E+00 |
| 10 | -2.742 | -2.558E-01 | 3.908E-01 | -1.396E+00 | 1.18E+01 | -1.234E+01 | 9.37E+00 | -5.151E+00 |
| 11 | 5.475 | -2.416E-02 | 1.424E-01 | -4.622E-01 | 8.541E-01 | -5.641E-01 | 2.714E-01 | -9.403E-02 |
| 12 | -10.384 | 1.731E-02 | 2.85E-01 | -6.718E-01 | 5.176E-01 | -2.527E-01 | 9.232E-02 | -2.503E-02 |
| 13 | -0.097 | 4.373E-02 | 1.785E-01 | -5.371E-01 | 3.476E-01 | -1.349E-01 | 3.714E-02 | -7.236E-03 |
| 14 | -14.269 | 6.137E-02 | 5.274E-02 | -2.244E-01 | 1.214E-01 | -4.222E-02 | 1.034E-02 | -1.804E-03 |
| 15 | -7.792 | -2.345E-01 | 2.065E-01 | -1.52E-01 | 7.008E-03 | -1.23E-03 | 1.559E-04 | -1.433E-05 |
| 16 | -5.825 | -1.547E-01 | 1.477E-01 | -1.029E-01 | 4.208E-03 | -7.445E-04 | 9.557E-05 | -8.883E-06 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 9 | 7.887E-01 | -6.554E-03 | -5.732E-02 | 1.556E-02 | -1.412E-03 |
| 10 | 2.024E+00 | -5.532E-01 | 9.966E-02 | -1.063E-02 | 5.074E-04 |
| 11 | 2.313E-02 | -3.93E-03 | 4.379E-04 | -2.877E-05 | 8.438E-07 |
| 12 | 4.94E-03 | -6.877E-04 | 6.383E-05 | -3.54E-06 | 8.859E-08 |
| 13 | 9.734E-04 | -8.502E-05 | 4.169E-06 | -6.671E-08 | -1.628E-09 |
| 14 | 2.227E-04 | -1.9E-05 | 1.064E-06 | -3.507E-08 | 5.142E-10 |
| 15 | 9.463E-07 | -4.383E-08 | 1.352E-09 | -2.495E-11 | 2.086E-13 |
| 16 | 5.909E-07 | -2.739E-08 | 8.396E-10 | -1.53E-11 | 1.253E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.76 | mm | 0.15 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.59 | mm | 0.117 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -53.28 | mm | 0.426 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.57 | mm | 0.221 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.79 | mm | 0.0383 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 298.74 | mm | 2.39 | printed | TABLE-US-00010 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -19.0114), `f_element4` (calculated -53.8868), `f_element7` (calculated
  302.606). The patent means something else, or the number was misread.
