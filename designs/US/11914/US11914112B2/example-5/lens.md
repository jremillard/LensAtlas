# Miniature camera lens, 6 elements, 4.76 mm, f/1.5

- lens: US11914112B2/example-5
- source: US11914112B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.76 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.93.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3958 | air | stop |
| 2 | 2.0544 | 0.5289 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.1312 | 0.1106 | air | asphere |
| 4 | 2.7939 | 0.6978 | 1.544 / 55.86 | element 2, asphere |
| 5 | 28.0294 | 0.03 | air | asphere |
| 6 | 18.3850 | 0.22 | 1.671 / 19.48 | element 3, asphere |
| 7 | 4.1490 | 0.3872 | air | asphere |
| 8 | 5.2473 | 0.2966 | 1.671 / 19.48 | element 4, asphere |
| 9 | 7.0627 | 0.5131 | air | asphere |
| 10 | -5.7185 | 0.4509 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.2921 | 0.047 | air | asphere |
| 12 | infinity | 0.4646 | 1.671 / 19.48 | filter or cover glass, asphere |
| 13 | infinity | 0.1876 | air | asphere |
| 14 | 8.3938 | 0.4981 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.6720 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.6637 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.9311609 | -1.043291E-02 | 1.760371E-02 | -6.196434E-02 | 8.610647E-02 | -7.314912E-02 | 3.526153E-02 | -8.731976E-03 | 8.605784E-04 |
| 3 | -20.04452 | 1.238831E-03 | -7.350352E-02 | 5.793895E-02 | 2.537194E-03 | -3.107975E-02 | 2.194658E-02 | -6.681762E-03 | 7.630071E-04 |
| 4 | -10.57112 | -8.84578E-03 | 1.083043E-03 | -7.314596E-02 | 1.812188E-01 | -1.697033E-01 | 8.29718E-02 | -2.100862E-02 | 2.104444E-03 |
| 5 | 0 | -9.385266E-02 | 7.936406E-02 | 1.567054E-01 | -4.482735E-01 | 4.437367E-01 | -2.197256E-01 | 5.453989E-02 | -5.420723E-03 |
| 6 | 0 | -8.045074E-02 | 1.303157E-01 | 9.301032E-02 | -4.181145E-01 | 4.374108E-01 | -2.119925E-01 | 4.863138E-02 | -4.036541E-03 |
| 7 | 1.020403 | -3.033634E-02 | 1.518297E-01 | -2.867581E-01 | 4.400089E-01 | -4.932727E-01 | 3.551165E-01 | -1.410168E-01 | 2.389119E-02 |
| 8 | 0.8684539 | -1.023699E-01 | 1.188053E-01 | -3.363288E-01 | 5.239835E-01 | -4.618569E-01 | 2.113834E-01 | -3.880001E-02 | 0 |
| 9 | -0.1760353 | -8.975278E-02 | 1.089459E-01 | -2.698296E-01 | 3.376063E-01 | -2.373344E-01 | 8.748526E-02 | 0 | 0 |
| 10 | 2.43182 | -1.177294E-03 | 6.921396E-02 | -1.023216E-01 | 6.01175E-02 | -2.090785E-02 | 4.062427E-03 | 0 | 0 |
| 11 | -5.502702 | 5.563313E-04 | 4.120378E-02 | -7.059317E-02 | 4.427337E-02 | -1.314158E-02 | 1.817732E-03 | 0 | 0 |
| 12 | 0 | 5.603432E-02 | -7.511613E-02 | 9.001608E-03 | 7.188733E-03 | -3.052976E-03 | 5.098394E-04 | 0 | 0 |
| 13 | 0 | 4.167721E-02 | -6.755624E-02 | 2.652477E-02 | -5.476707E-03 | 6.147975E-04 | -2.885454E-05 | 0 | 0 |
| 14 | 5.020961 | -2.218884E-01 | 1.02076E-01 | -2.507987E-02 | 3.778383E-03 | -3.514367E-04 | 1.873152E-05 | 0 | 0 |
| 15 | -8.793187 | -1.034744E-01 | 4.549483E-02 | -1.233487E-02 | 2.086271E-03 | -2.197373E-04 | 1.31201E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 2.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
