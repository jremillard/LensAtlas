# Miniature camera lens, 7 elements, 3.864 mm, f/2

- lens: US10488623B2/table-5
- source: US10488623B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.864
- f_number: 2
- half_field_deg: 40.165
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.864 mm at f/2, with a half field of
40.165 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.252 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 40.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.758 | 0.586 | 1.5435 / 56.09 | element 1, asphere |
| 2 | 3.619 | 0.065 | air | asphere |
| 3 | 4.026 | 0.196 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 2.806 | 0.193 | air | asphere |
| 5 | 6.915 | 0.519 | 1.5435 / 56.09 | element 3, asphere |
| 6 | -8.606 | 0.081 | air | asphere |
| 7 | -14.058 | 0.334 | 2.1624 / 56.09 | element 4, asphere |
| 8 | -6.231 | 0.359 | air | asphere |
| 9 | 3.457 | 0.171 | 1.6355 / 23.97 | element 5, asphere |
| 10 | 4.500 | 0.274 | air | asphere |
| 11 | -6.928 | 0.17 | 1.9809 / 56.09 | element 6, asphere |
| 12 | -6.406 | 0.369 | air | asphere |
| 13 | -8.107176836 | 0.388 | 1.5348 / 55.72 | element 7, asphere |
| 14 | 2.037370028 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.39988 | -2.0565E-03 | 2.6418E-02 | -8.7014E-02 | 1.7214E-01 | -1.814E-01 | 9.5837E-02 | -1.9267E-02 |
| 2 | 9.4692 | -1.6004E-01 | 1.2335E-01 | -2.0074E-02 | -1.6418E-01 | 1.9841E-01 | -1.1344E-01 | 2.5645E-02 |
| 3 | 12.582 | -2.6738E-01 | 2.4396E-01 | -2.7045E-02 | -3.2363E-01 | 3.3299E-01 | -1.1092E-01 | -1.6743E-03 |
| 4 | 6.7839 | -1.769E-01 | 1.3716E-01 | -1.9475E-02 | -5.7138E-02 | -3.6375E-01 | 6.306E-01 | -3.0455E-01 |
| 5 | 45.471 | -8.7804E-02 | -1.3428E-02 | 3.2059E-01 | -1.418E+00 | 2.4807E+00 | -2.1398E+00 | 7.2685E-01 |
| 6 | 0 | -4.7928E-02 | -2.8224E-02 | -1.0559E-03 | -3.0062E-03 | -3.4008E-03 | 8.9042E-05 | 4.466E-03 |
| 7 | 0 | -3.6835E-03 | -4.946E-03 | 6.5434E-04 | 1.4014E-03 | -4.6108E-04 | 3.993E-03 | 1.5009E-04 |
| 8 | -78.872 | -9.2122E-02 | 1.1684E-01 | -1.4155E-01 | 7.7765E-03 | 1.6025E-01 | -1.5037E-01 | 4.514E-02 |
| 9 | 7.1191 | -3.0678E-01 | 2.4496E-01 | -3.4384E-01 | 3.1828E-01 | -2.8474E-01 | 1.6868E-01 | -4.7983E-02 |
| 10 | -86.961 | -2.1312E-01 | 3.129E-02 | 1.8925E-01 | -3.2682E-01 | 2.5562E-01 | -1.0061E-01 | 1.4738E-02 |
| 11 | 24.556 | -9.004E-03 | -9.6059E-02 | 1.4641E-01 | -1.438E-01 | 7.1047E-02 | -1.7786E-02 | 1.5891E-03 |
| 12 | -97.274 | 4.4015E-02 | -4.3823E-03 | -4.6309E-02 | 2.9871E-02 | -8.0173E-03 | 1.0374E-03 | -5.3308E-05 |
| 13 | 5.6558 | -2.5423E-01 | 1.8901E-01 | -8.2801E-02 | 2.4135E-02 | -4.2524E-03 | 3.933E-04 | -1.3975E-05 |
| 14 | -15.074 | -1.5715E-01 | 9.7324E-02 | -4.5903E-02 | 1.2887E-02 | -2.1025E-03 | 1.8216E-04 | -6.5012E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.864 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.165 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 14 is 1.2887E-02, the patent text has 1.887E-02. It has one
  digit less than the other numbers, so a digit is lost. Only so do the rays of the whole field
  meet, and only so does the printed image height follow.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
