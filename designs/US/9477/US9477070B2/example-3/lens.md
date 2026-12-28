# Camera lens, 17 elements, 18.61 mm, f/3.65

- lens: US9477070B2/example-3
- source: US9477070B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.61
- f_number: 3.65
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 7 aspheric surfaces. The focal length is 18.61 mm at f/3.65, with a half field of 40.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.79754 | 1.61 | 1.92286 / 18.9 | element 1 |
| 2 | 54.96869 | 5.744 | 1.59282 / 68.63 | element 2 |
| 3 | 643.36526 | 0.1 | air |  |
| 4 | 47.32835 | 4.136 | 1.72916 / 54.68 | element 3 |
| 5 | 139.85119 | 0.514 | air |  |
| 6 | 95.44392 | 1.1 | 1.883 / 40.76 | element 4 |
| 7 | 14.5 | 0.2 | 1.51876 / 54.04 | element 5 |
| 8 | 13.5865 | 6.61 | air | asphere |
| 9 | -47.23446 | 0.85 | 1.883 / 40.76 | element 6 |
| 10 | 56.99527 | 0.1 | air |  |
| 11 | 30.13973 | 4.4 | 1.92286 / 18.9 | element 7 |
| 12 | -51.44994 | 3.314 | air |  |
| 13 | -27.74023 | 1 | 1.80139 / 45.45 | element 8, asphere |
| 14 | 478.12059 | 17.782 | air | asphere |
| 15 | 22.913 | 3.097 | 1.58913 / 61.15 | element 9, asphere |
| 16 | -154.55358 | 1.3 | air | asphere |
| 17 | infinity | 2.8 | air | stop |
| 18 | 27.32893 | 5.01 | 1.497 / 81.54 | element 10 |
| 19 | -15.90601 | 0.7 | 1.92286 / 20.88 | element 11 |
| 20 | -39.69395 | 1.5 | air |  |
| 21 | -38.3917 | 3.01 | 1.92119 / 23.96 | element 12 |
| 22 | -16.67513 | 0.8 | 1.65412 / 39.68 | element 13 |
| 23 | 45.8484 | 4.839 | air |  |
| 24 | 25.00941 | 4.2 | 1.7725 / 49.47 | element 14, asphere |
| 25 | -27.74587 | 4.468 | air | asphere |
| 26 | -17.82788 | 0.81 | 1.83481 / 42.73 | element 15 |
| 27 | 20 | 4.031 | 1.54814 / 45.79 | element 16 |
| 28 | -51.14899 | 2 | air |  |
| 29 | -4009.52707 | 2.636 | 1.48749 / 70.23 | element 17 |
| 30 | -82.12123 | 3 | air |  |
| 31 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 32 | infinity | 14.718 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 5.8487396E-06 | -1.5115674E-05 | 1.7438429E-06 | -1.1341123E-07 | -3.8782727E-08 | 3.5567798E-09 | 2.5849753E-10 |
| 13 | 0 | -1.5147001E-04 | -1.8164847E-05 | -2.2479702E-06 | 5.4850426E-07 | 3.5219496E-08 | -3.5368958E-09 | -4.9370176E-10 |
| 14 | 0 | -1.6613155E-04 | -1.5411807E-05 | -7.17055E-07 | 9.9605595E-08 | 4.8798261E-08 | 1.9769896E-09 | -5.8162837E-10 |
| 15 | 0 | -3.650058E-05 | 1.2006343E-05 | -3.3912355E-06 | 2.2635353E-07 | 2.2183467E-08 | -6.6661665E-10 | -4.9108293E-10 |
| 16 | 0 | -1.320349E-05 | 1.0963961E-05 | -2.1759789E-06 | 1.8496919E-07 | 1.8740856E-08 | -1.8437431E-09 | -2.8736728E-10 |
| 24 | 0 | 9.0482562E-06 | -9.3317689E-06 | 2.6904039E-08 | 2.0406814E-07 | 3.733227E-09 | -3.0080183E-09 | 6.9438274E-12 |
| 25 | 0 | 1.2416281E-05 | 1.1936992E-05 | 7.4522501E-07 | 3.3495116E-08 | 1.1405804E-08 | -7.8090925E-10 | -3.6372656E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -3.1166865E-11 | -3.8746775E-13 | 5.0736515E-14 | 0 | 0 | 0 | 0 |
| 13 | -1.5467949E-11 | 1.6093561E-12 | 3.7927204E-13 | 2.5917651E-14 | -3.2287953E-15 | 6.4945764E-16 | -7.9730362E-17 |
| 14 | -5.8758678E-11 | -8.2187999E-13 | 1.2294185E-12 | -2.9540673E-14 | -5.1995406E-14 | 1.1508454E-14 | -6.8869553E-16 |
| 15 | 2.9108364E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 2.1003029E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 1.9773408E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | 3.5441206E-11 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.61 | mm | 0.0744 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
