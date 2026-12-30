# Miniature camera lens, 5 elements, 3.87 mm, f/2.4

- lens: US9529177B2/example-5
- source: US9529177B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.87 mm at f/2.4, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0828 | air | stop |
| 2 | 2.0881 | 0.6793 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.8601 | 0.0998 | air | asphere |
| 4 | -3.9828 | 0.2501 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 70.8260 | 0.5741 | air | asphere |
| 6 | -0.9055 | 0.4262 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.7275 | 0.2148 | air | asphere |
| 8 | -10.3044 | 0.55 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 4.1241 | 0.3726 | air | asphere |
| 10 | -5.4045 | 0.4992 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 36.3812 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.3375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0008191 | 4.6722147E-02 | -1.1611541E+00 | 3.373717E+00 | 3.0290762E+00 | -4.3400857E+01 | 1.1554144E+02 | -1.5066088E+02 | 9.9922254E+01 | -2.7042508E+01 |
| 3 | -5.7127139 | -1.1761086E-01 | 1.5519716E-01 | -2.6817037E+00 | 1.2871593E+01 | -3.3941262E+01 | 5.2886878E+01 | -4.8595585E+01 | 2.4509128E+01 | -5.2976748E+00 |
| 4 | 12.270702 | -6.6900825E-02 | 1.5318569E+00 | -2.7867029E+00 | -5.6979842E+00 | 3.4144571E+01 | -6.8252484E+01 | 7.2332798E+01 | -4.0157654E+01 | 9.1569466E+00 |
| 5 | -11.000009 | 1.6855064E-01 | 4.9221014E-01 | -1.9699231E+00 | 5.4498915E+00 | -1.2724336E+01 | 2.1218812E+01 | -2.2417555E+01 | 1.3469769E+01 | -3.4712626E+00 |
| 6 | -1.52194916 | -2.2576245E-01 | 2.0786067E+00 | -8.6724175E+00 | 2.6253256E+01 | -5.4769626E+01 | 7.5913273E+01 | -6.5372217E+01 | 3.1264227E+01 | -6.3088278E+00 |
| 7 | -4.6051858 | -1.1912378E+00 | 2.5214943E+00 | -2.1863501E+00 | 1.585862E+00 | -5.0666119E+00 | 1.2174442E+01 | -1.3818543E+01 | 7.5526178E+00 | -1.6307936E+00 |
| 8 | -10.9896263 | -7.1715498E-02 | 2.3422079E+00 | -1.1099582E+01 | 2.5717494E+01 | -3.5480981E+01 | 3.0512747E+01 | -1.602274E+01 | 4.6783367E+00 | -5.7863736E-01 |
| 9 | -5.5031772 | -3.4114623E-01 | 2.7582806E-01 | -1.0745595E-01 | 2.0901929E-01 | -2.9289515E-01 | 1.820821E-01 | -5.2279641E-02 | 2.3138949E-03 | 1.6192282E-03 |
| 10 | -4.1565915 | 3.7146643E-02 | -2.0594692E-01 | 5.6228917E-01 | -1.0325426E+00 | 1.1739396E+00 | -8.1797071E-01 | 3.4352798E-01 | -8.0022331E-02 | 7.933383E-03 |
| 11 | -11.000009 | 6.1422362E-02 | -1.7722568E-02 | 1.6522995E-02 | -1.7462912E-01 | 2.5281878E-01 | -1.7237769E-01 | 6.5324146E-02 | -1.3301887E-02 | 1.1298307E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
