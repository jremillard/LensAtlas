# Miniature camera lens, 6 elements, 4.085 mm, f/2.04

- lens: US10025074B2/example-5
- source: US10025074B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.085
- f_number: 2.04
- half_field_deg: 43.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.085 mm at f/2.04, with a half field of
43.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.722 | 0.604 | 1.543 / 56 | element 1, asphere |
| 4 | 17.431 | 0.03 | air | asphere |
| 5 | 7.3719 | 0.217 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.0671 | 0.37 | air | asphere |
| 7 | -61.5151 | 0.4 | 1.543 / 56 | element 3, asphere |
| 8 | -31.211 | 0.138 | air | asphere |
| 9 | 7.4295 | 0.332 | 1.635 / 23.9 | element 4, asphere |
| 10 | 4.4325 | 0.335 | air | asphere |
| 11 | 11.9946 | 0.72 | 1.534 / 55.64 | element 5, asphere |
| 12 | -2.4448 | 0.565 | air | asphere |
| 13 | 3.7063 | 0.47 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.1708 | 0.58 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1628 | 0 | -4.8659E-03 | 0 | 1.32146E-02 | 0 | -3.67945E-02 | 0 |
| 4 | 10 | 0 | -2.09606E-02 | 0 | 1.93505E-02 | 0 | -3.11485E-03 | 0 |
| 5 | -10 | 0 | -2.20114E-02 | 0 | 4.83575E-02 | 0 | -3.96278E-02 | 0 |
| 6 | -20 | 0 | 7.45178E-02 | 0 | 9.21614E-02 | 0 | -6.38556E-01 | 0 |
| 7 | -10 | 0 | -1.73509E-02 | 0 | -6.00548E-02 | 0 | 1.38364E-02 | 0 |
| 8 | 10 | 0 | -6.61809E-02 | 0 | -1.04208E-02 | 0 | 4.86908E-02 | 0 |
| 9 | -10 | -8.47332E-04 | -1.76463E-01 | -1.54928E-01 | 3.19294E-01 | 1.73265E-02 | -1.64588E-01 | -7.57615E-02 |
| 10 | 0.5526 | 2.29791E-02 | -2.61411E-01 | 8.27372E-02 | 5.07384E-02 | 1.4119E-02 | -2.99821E-02 | -7.80697E-03 |
| 11 | 9.9966 | -1.81143E-02 | 2.26706E-02 | -1.06287E-01 | 3.3986E-02 | 2.94021E-02 | 5.20691E-04 | -1.32349E-02 |
| 12 | -8.3059 | -6.34832E-02 | 2.10167E-03 | -2.25449E-03 | -2.27436E-02 | 1.22716E-02 | 1.20061E-02 | -1.13261E-03 |
| 13 | 0.2723 | -1.088E-01 | -3.24152E-01 | 1.55031E-01 | 3.37707E-02 | -5.53883E-03 | -1.14338E-02 | 4.91083E-04 |
| 14 | -8.0033 | 5.96387E-02 | -2.24754E-01 | 1.09051E-01 | 2.83634E-02 | -3.82697E-02 | 8.40073E-03 | 1.9494E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 2.67131E-02 | 0 | -2.07351E-03 | 0 | -9.92828E-03 | 0 | 0 |
| 4 | -2.70219E-02 | 0 | 1.21655E-02 | 0 | -5.96243E-03 | 0 | 0 |
| 5 | 9.45418E-02 | 0 | -1.41545E-01 | 0 | 1.01735E-01 | 0 | -2.90403E-02 |
| 6 | 1.85991E+00 | 0 | -2.73398E+00 | 0 | 2.05419E+00 | 0 | -6.13763E-01 |
| 7 | 3.26878E-02 | 0 | -1.04093E-01 | 0 | 7.90389E-02 | 0 | -5.66629E-03 |
| 8 | -1.35727E-01 | 0 | 7.71134E-02 | 0 | 9.52464E-03 | 0 | -1.0228E-02 |
| 9 | 2.83133E-02 | 5.81984E-02 | 1.36016E-02 | 9.6255E-04 | -3.49911E-03 | -1.86706E-02 | -1.00859E-02 |
| 10 | -9.80218E-03 | 3.48741E-03 | 1.62445E-03 | 2.0122E-03 | 4.39038E-03 | 1.48247E-03 | -4.92651E-04 |
| 11 | -3.03724E-03 | 3.04846E-03 | -1.99515E-03 | 1.79793E-03 | -1.11006E-03 | 6.67673E-04 | 2.76693E-04 |
| 12 | -2.31183E-03 | -6.11774E-04 | -1.7226E-04 | 2.81394E-04 | 6.0918E-05 | -5.62465E-05 | 6.43975E-07 |
| 13 | 1.29909E-03 | 2.63462E-05 | -1.10439E-04 | 1.74156E-06 | 5.44795E-06 | -6.66036E-07 | 7.39889E-09 |
| 14 | 2.16244E-04 | 4.92967E-05 | -1.19146E-04 | -2.76325E-06 | 1.23642E-05 | -3.39262E-07 | -3.74449E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 9.3314E-03 | 1.25272E-02 | 7.47234E-03 | -1.17022E-02 |
| 10 | -1.25568E-03 | -9.5858E-04 | -5.51214E-05 | 3.90407E-04 |
| 11 | -5.42444E-05 | -1.62684E-04 | -2.36106E-05 | 3.30502E-05 |
| 12 | 3.5748E-06 | 1.62846E-06 | -1.39081E-07 | -2.84321E-07 |
| 13 | -8.02443E-10 | -1.79188E-09 | -1.61528E-10 | 1.68421E-10 |
| 14 | -3.75678E-09 | 2.24776E-10 | 3.44664E-10 | 1.93676E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.085 | mm | 0.0163 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.239 | mm | 0.0659 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -18.084 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -3.425 | mm | 0.0274 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
