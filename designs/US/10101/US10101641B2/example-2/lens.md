# Wide-angle lens, 19 elements, -4.87 mm, f/2.03

- lens: US10101641B2/example-2
- source: US10101641B2
- example: Example 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.87
- f_number: 2.03
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens, projection display device, and
imaging apparatus". It has 19 elements and 4 aspheric surfaces. The focal length is -4.87 mm at
f/2.03, with a half field of 64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.5802 | 3.0043 | 1.58313 / 59.46 | element 1, asphere |
| 2 | 12.3786 | 15.4784 | air | asphere |
| 3 | 507.29 | 2.1459 | 1.744 / 44.79 | element 2 |
| 4 | 12.9869 | 14.3243 | air |  |
| 5 | -15.301 | 8.5845 | 1.8515 / 40.78 | element 3 |
| 6 | -21.0742 | 0.2575 | air |  |
| 7 | 31.8504 | 4.8775 | 1.8515 / 40.78 | element 4 |
| 8 | -81.5108 | 8.8838 | air |  |
| 9 | -23.2547 | 7.3793 | 1.64769 / 33.79 | element 5 |
| 10 | -67.1387 | 0.4262 | air |  |
| 11 | -165.7439 | 5.4634 | 1.497 / 81.61 | element 6 |
| 12 | -13.4214 | 0.932 | 1.56732 / 42.82 | element 7 |
| 13 | -20.8682 | 1.5089 | air |  |
| 14 | 36.6796 | 7.0167 | 1.497 / 81.61 | element 8 |
| 15 | -17.7412 | 1.0021 | 1.84666 / 23.78 | element 9 |
| 16 | 833.0951 | 23.3711 | air |  |
| 17 | 68.6043 | 6.2918 | 1.58313 / 59.46 | element 10, asphere |
| 18 | -27.4933 | 35.613 | air | asphere |
| 19 | 70.8919 | 6.4257 | 1.84666 / 23.78 | element 11 |
| 20 | -131.499 | 48.716 | air |  |
| 21 | -49.7914 | 0.9352 | 1.51633 / 64.14 | element 12 |
| 22 | 71.2349 | 0.6338 | air |  |
| 23 | 326.5847 | 1.8753 | 1.84666 / 23.78 | element 13 |
| 24 | -78.8062 | 11.387 | air |  |
| 25 | 25.2894 | 3.5334 | 1.59522 / 67.73 | element 14 |
| 26 | -199.8327 | 5.8321 | air |  |
| 27 | 14.7794 | 2.4604 | 1.53172 / 48.84 | element 15 |
| 28 | 11.7195 | 8.2505 | air |  |
| 29 | -15.4939 | 0.7873 | 1.84666 / 23.78 | element 16 |
| 30 | 62.5818 | 5.7561 | 1.497 / 81.61 | element 17 |
| 31 | -21.2039 | 0.025 | air |  |
| 32 | 62.5352 | 4.6047 | 1.497 / 81.61 | element 18 |
| 33 | -28.4246 | 14.1231 | air |  |
| 34 | 46.1305 | 4.2014 | 1.89286 / 20.36 | element 19 |
| 35 | -311.3375 | 15.4506 | air |  |
| 36 | infinity | 21.4592 | 1.51633 / 64.14 |  |
| 37 | infinity | -0.015506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.00000168176 | 5.38680509E-05 | 1.80103419E-05 | -1.43126166E-06 | 2.85483299E-08 | 8.50659556E-10 | -3.53627008E-11 | 7.92523988E-14 |
| 2 | -1.123323305 | 7.739679E-04 | -1.93634763E-04 | 5.10201098E-05 | -7.66400884E-06 | 8.21651063E-07 | -6.38133075E-08 | 3.55356724E-09 |
| 17 | -15.9999937 | -2.82676642E-04 | 7.84311318E-05 | -8.69897276E-06 | 1.09555597E-06 | -2.3365134E-07 | 3.00197548E-08 | -1.87398554E-09 |
| 18 | -2.10861776 | -4.11006138E-04 | 1.08786108E-04 | -3.29483081E-06 | -6.55013227E-07 | 7.38911402E-08 | -4.55402877E-09 | 2.77830986E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 1.94947299E-14 | -2.83282854E-16 | -5.06046815E-18 | 1.03163644E-19 | -5.0234979E-21 | 3.85356583E-23 | 5.91469675E-24 |
| 2 | -1.43779627E-10 | 4.35728573E-12 | -9.31997185E-14 | 1.32350621E-15 | -2.02133678E-17 | -3.65242046E-19 | 2.00267739E-20 |
| 17 | 3.04303353E-11 | 1.53298945E-12 | 8.94847802E-14 | -1.82349008E-14 | 8.31005763E-16 | -1.46593312E-17 | 7.3411742E-20 |
| 18 | -1.13089943E-11 | 2.0460494E-14 | 6.99647396E-16 | 8.87223273E-16 | -5.00308454E-17 | 1.31688245E-18 | -1.82682511E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.87 | mm | 0.0195 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
