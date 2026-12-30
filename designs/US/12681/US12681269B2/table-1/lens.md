# Miniature camera lens, 9 elements, 6.6259 mm, f/1.5

- lens: US12681269B2/table-1
- source: US12681269B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6259
- f_number: 1.5
- half_field_deg: 40.9165
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.6259 mm at f/1.5, with a
half field of 40.9165 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.9165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.043 | 1.159 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.656 | 0.1 | air | asphere |
| 3 | 4.334 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 3.032 | 0.5 | air | asphere |
| 5 | 7.504 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.333 | 0.122 | air | asphere |
| 7 | 7.880 | 0.25 | 1.544 / 55.99 | element 4, asphere |
| 8 | 24.339 | 0.507 | air | asphere |
| 9 | 1649.852 | 0.366 | 1.671 / 19.24 | element 5, asphere |
| 10 | 20.455 | 0.125 | air | asphere |
| 11 | 29.176 | 0.364 | 1.544 / 55.99 | element 6, asphere |
| 12 | -44.767 | 0.391 | air | asphere |
| 13 | 6.545 | 0.36 | 1.614 / 25.94 | element 7, asphere |
| 14 | 3.107 | 0.168 | air | asphere |
| 15 | 2.173 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 7.388 | 0.842 | air | asphere |
| 17 | 4.383 | 0.42 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.933 | 0.326 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.701 | 2.807E-03 | -6.304E-04 | 3.24E-03 | -5.46E-03 | 5.283E-03 | -3.248E-03 | 1.333E-03 | -3.736E-04 | 7.17E-05 | -9.263E-06 | 7.712E-07 | -3.768E-08 | 0 | -3.135E-12 |
| 2 | -10.585 | -1.902E-02 | 3.277E-02 | -4.118E-02 | 4.475E-02 | -4.087E-02 | 2.908E-02 | -1.546E-02 | 6.039E-03 | -1.714E-03 | 3.481E-04 | -4.918E-05 | 4.582E-06 | 0 | 6.249E-09 |
| 3 | -12.481 | -3.207E-02 | 4.658E-02 | -5.006E-02 | 4.974E-02 | -4.451E-02 | 3.165E-02 | -1.667E-02 | 6.351E-03 | -1.73E-03 | 3.316E-04 | -4.338E-05 | 3.666E-06 | 0 | 3.832E-09 |
| 4 | -5.073 | -1.871E-02 | 1.851E-02 | 5.126E-03 | -3.072E-02 | 3.784E-02 | -2.331E-02 | 3.587E-03 | 6.085E-03 | -5.692E-03 | 2.558E-03 | -6.915E-04 | 1.14E-04 | 0 | 4.243E-07 |
| 5 | -25.2 | -1.167E-02 | 1.437E-02 | -2.689E-02 | 4.622E-02 | -6.394E-02 | 6.482E-02 | -4.758E-02 | 2.533E-02 | -9.772E-03 | 2.704E-03 | -5.231E-04 | 6.701E-05 | 0 | 1.731E-07 |
| 6 | -91.753 | 1.732E-03 | -4.945E-02 | 1.874E-01 | -4.863E-01 | 8.463E-01 | -1.026E+00 | 8.874E-01 | -5.552E-01 | 2.518E-01 | -8.193E-02 | 1.864E-02 | -2.815E-03 | 0 | -1.028E-05 |
| 7 | -75.877 | -1.684E-03 | -7.525E-03 | 1.06E-02 | -1.235E-02 | 1.071E-03 | 1.439E-02 | -1.989E-02 | 1.425E-02 | -6.358E-03 | 1.848E-03 | -3.47E-04 | 3.98E-05 | -2.414E-06 | 5.162E-08 |
| 8 | 64.535 | -2.313E-03 | -4.735E-02 | 1.917E-01 | -4.776E-01 | 7.816E-01 | -8.842E-01 | 7.108E-01 | -4.118E-01 | 1.724E-01 | -5.166E-02 | 1.079E-02 | -1.491E-03 | 1.225E-04 | -4.524E-06 |
| 9 | -1 | -1.681E-02 | -2.991E-02 | 1.093E-01 | -2.34E-01 | 3.342E-01 | -3.343E-01 | 2.396E-01 | -1.242E-01 | 4.66E-02 | -1.249E-02 | 2.33E-03 | -2.868E-04 | 2.091E-05 | -6.834E-07 |
| 10 | -1 | -1.154E-02 | -1.923E-02 | 2.658E-02 | -2.341E-02 | 1.612E-02 | -1.027E-02 | 6.042E-03 | -2.874E-03 | 9.998E-04 | -2.421E-04 | 3.94E-05 | -4.091E-06 | 2.441E-07 | -6.345E-09 |
| 11 | 66.791 | 2.506E-02 | -4.179E-02 | 2.091E-02 | 9.703E-03 | -2.41E-02 | 1.917E-02 | -9.076E-03 | 2.856E-03 | -6.195E-04 | 9.318E-05 | -9.552E-06 | 6.367E-07 | -2.487E-08 | 4.317E-10 |
| 12 | 98 | 2.321E-02 | -2.966E-02 | 1.093E-02 | 4.334E-03 | -8.136E-03 | 5.065E-03 | -1.868E-03 | 4.542E-04 | -7.596E-05 | 8.936E-06 | -7.48E-07 | 4.395E-08 | -1.667E-09 | 3.075E-11 |
| 13 | -1 | -4.517E-02 | 5.065E-02 | -4.388E-02 | 2.731E-02 | -1.227E-02 | 3.996E-03 | -9.624E-04 | 1.749E-04 | -2.424E-05 | 2.543E-06 | -1.956E-07 | 1.032E-08 | -3.305E-10 | 4.799E-12 |
| 14 | -24.47 | -7.362E-02 | 5.907E-02 | -3.936E-02 | 2.098E-02 | -8.307E-03 | 2.345E-03 | -4.699E-04 | 6.688E-05 | -6.702E-06 | 4.629E-07 | -2.113E-08 | 5.88E-10 | -8.369E-12 | 3.571E-14 |
| 15 | -9.096 | -9.078E-05 | 1.313E-03 | -7.238E-03 | 4.985E-03 | -2.161E-03 | 6.254E-04 | -1.238E-04 | 1.718E-05 | -1.688E-06 | 1.167E-07 | -5.536E-09 | 1.709E-10 | -3.083E-12 | 2.456E-14 |
| 16 | -100 | 6.394E-02 | -3.548E-02 | 1.264E-02 | -3.829E-03 | 9E-04 | -1.543E-04 | 1.893E-05 | -1.659E-06 | 1.035E-07 | -4.556E-09 | 1.381E-10 | -2.744E-12 | 3.217E-14 | -1.686E-16 |
| 17 | -33.421 | -8.13E-02 | 2.008E-02 | -2.406E-03 | -1.33E-05 | 5.672E-05 | -1.041E-05 | 1.075E-06 | -7.372E-08 | 3.514E-09 | -1.173E-10 | 2.694E-12 | -4.053E-14 | 3.596E-16 | -1.426E-18 |
| 18 | -7.868 | -4.8E-02 | 1.108E-02 | -1.281E-03 | -8.09E-05 | 4.87E-05 | -7.238E-06 | 5.882E-07 | -2.901E-08 | 8.484E-10 | -1.155E-11 | -8.27E-14 | 5.834E-15 | -8.672E-17 | 4.611E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6259 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
