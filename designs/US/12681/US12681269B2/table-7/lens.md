# Miniature camera lens, 9 elements, 6.7057 mm, f/1.5

- lens: US12681269B2/table-7
- source: US12681269B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7057
- f_number: 1.5
- half_field_deg: 40.6305
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.7057 mm at f/1.5, with a
half field of 40.6305 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.6305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.031 | 1.191 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.721 | 0.1 | air | asphere |
| 3 | 4.187 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.931 | 0.51 | air | asphere |
| 5 | 7.369 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.199 | 0.122 | air | asphere |
| 7 | 7.709 | 0.25 | 1.544 / 55.99 | element 4, asphere |
| 8 | 24.881 | 0.519 | air | asphere |
| 9 | 139.745 | 0.337 | 1.671 / 19.24 | element 5, asphere |
| 10 | 32.612 | 0.136 | air | asphere |
| 11 | 87.807 | 0.33 | 1.544 / 55.99 | element 6, asphere |
| 12 | 87.383 | 0.358 | air | asphere |
| 13 | 5.801 | 0.384 | 1.614 / 25.94 | element 7, asphere |
| 14 | 3.084 | 0.175 | air | asphere |
| 15 | 2.207 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 7.813 | 0.86 | air | asphere |
| 17 | 4.871 | 0.42 | 1.535 / 55.74 | element 9, asphere |
| 18 | 2.018 | 0.309 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.793 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.697 | 2.569E-03 | -3.483E-04 | 3.734E-03 | -7.009E-03 | 7.06E-03 | -4.435E-03 | 1.852E-03 | -5.295E-04 | 1.044E-04 | -1.403E-05 | 1.247E-06 | -6.849E-08 | 2.028E-09 | -2.271E-11 |
| 2 | -10.072 | -1.746E-02 | 2.823E-02 | -3.516E-02 | 4.032E-02 | -3.904E-02 | 2.874E-02 | -1.546E-02 | 6.022E-03 | -1.69E-03 | 3.379E-04 | -4.685E-05 | 4.277E-06 | -2.31E-07 | 5.589E-09 |
| 3 | -11.744 | -2.977E-02 | 3.855E-02 | -3.674E-02 | 3.7E-02 | -3.734E-02 | 2.98E-02 | -1.71E-02 | 6.948E-03 | -1.995E-03 | 4.008E-04 | -5.496E-05 | 4.89E-06 | -2.537E-07 | 5.822E-09 |
| 4 | -4.059 | -1.981E-02 | 2.254E-02 | -6.441E-03 | -1.089E-02 | 2.03E-02 | -1.916E-02 | 1.115E-02 | -3.486E-03 | 3.221E-05 | 4.53E-04 | -1.93E-04 | 3.97E-05 | -4.219E-06 | 1.85E-07 |
| 5 | -23.13 | -1.281E-02 | 2.199E-02 | -4.991E-02 | 8.827E-02 | -1.137E-01 | 1.049E-01 | -7.019E-02 | 3.438E-02 | -1.234E-02 | 3.214E-03 | -5.914E-04 | 7.28E-05 | -5.364E-06 | 1.781E-07 |
| 6 | -92.602 | 1.953E-03 | -4.943E-02 | 1.872E-01 | -4.888E-01 | 8.536E-01 | -1.037E+00 | 8.978E-01 | -5.622E-01 | 2.55E-01 | -8.301E-02 | 1.889E-02 | -2.851E-03 | 2.564E-04 | -1.04E-05 |
| 7 | -76.157 | -2.007E-03 | -7.011E-03 | 1.039E-02 | -1.228E-02 | 7.313E-04 | 1.506E-02 | -2.063E-02 | 1.479E-02 | -6.642E-03 | 1.953E-03 | -3.743E-04 | 4.447E-05 | -2.885E-06 | 7.279E-08 |
| 8 | 70.831 | -4.414E-03 | -4.503E-02 | 1.941E-01 | -4.949E-01 | 8.21E-01 | -9.366E-01 | 7.566E-01 | -4.394E-01 | 1.84E-01 | -5.507E-02 | 1.148E-02 | -1.581E-03 | 1.294E-04 | -4.762E-06 |
| 9 | 0 | -2.505E-02 | -1.277E-03 | 4.276E-02 | -1.346E-01 | 2.337E-01 | -2.631E-01 | 2.036E-01 | -1.112E-01 | 4.33E-02 | -1.193E-02 | 2.27E-03 | -2.838E-04 | 2.095E-05 | -6.918E-07 |
| 10 | 0 | -1.511E-02 | 3.251E-03 | -1.765E-02 | 2.844E-02 | -2.36E-02 | 1.016E-02 | -9.617E-04 | -1.375E-03 | 8.507E-04 | -2.555E-04 | 4.603E-05 | -5.039E-06 | 3.092E-07 | -8.144E-09 |
| 11 | 99 | 2.646E-02 | -2.971E-02 | -8.041E-03 | 4.562E-02 | -5.17E-02 | 3.328E-02 | -1.406E-02 | 4.09E-03 | -8.353E-04 | 1.196E-04 | -1.175E-05 | 7.545E-07 | -2.851E-08 | 4.805E-10 |
| 12 | -99 | 1.623E-02 | -1.338E-02 | -2.094E-02 | 4.097E-02 | -3.48E-02 | 1.82E-02 | -6.419E-03 | 1.588E-03 | -2.8E-04 | 3.53E-05 | -3.131E-06 | 1.871E-07 | -6.799E-09 | 1.139E-10 |
| 13 | 0 | -5.069E-02 | 6.241E-02 | -6.171E-02 | 4.333E-02 | -2.169E-02 | 7.876E-03 | -2.124E-03 | 4.31E-04 | -6.569E-05 | 7.395E-06 | -5.935E-07 | 3.192E-08 | -1.026E-09 | 1.482E-11 |
| 14 | -22.243 | -7.139E-02 | 6.157E-02 | -4.524E-02 | 2.562E-02 | -1.033E-02 | 2.909E-03 | -5.772E-04 | 8.136E-05 | -8.12E-06 | 5.642E-07 | -2.635E-08 | 7.735E-10 | -1.247E-11 | 7.805E-14 |
| 15 | -7.872 | 1.572E-04 | 6.045E-07 | -5.602E-03 | 3.554E-03 | -1.337E-03 | 3.286E-04 | -5.461E-05 | 6.353E-06 | -5.271E-07 | 3.101E-08 | -1.251E-09 | 3.22E-11 | -4.581E-13 | 2.507E-15 |
| 16 | -99 | 5.894E-02 | -3.202E-02 | 1.067E-02 | -2.99E-03 | 6.576E-04 | -1.074E-04 | 1.278E-05 | -1.096E-06 | 6.74E-08 | -2.932E-09 | 8.793E-11 | -1.729E-12 | 2.006E-14 | -1.041E-16 |
| 17 | -33.406 | -8.672E-02 | 2.355E-02 | -3.335E-03 | 1.143E-04 | 4.885E-05 | -1.063E-05 | 1.16E-06 | -8.162E-08 | 3.945E-09 | -1.327E-10 | 3.06E-12 | -4.614E-14 | 4.099E-16 | -1.626E-18 |
| 18 | -7.02 | -5.141E-02 | 1.261E-02 | -1.507E-03 | -9.996E-05 | 6.328E-05 | -1.019E-05 | 9.3E-07 | -5.459E-08 | 2.145E-09 | -5.651E-11 | 9.708E-13 | -1.013E-14 | 5.461E-17 | -9.418E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7057 | mm | 0.0268 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
