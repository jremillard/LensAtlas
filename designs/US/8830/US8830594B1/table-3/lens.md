# Miniature camera lens, 6 elements, 3.55 mm, f/2

- lens: US8830594B1/table-3
- source: US8830594B1
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.55 mm at f/2, with a half field of
40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.193 | air | stop |
| 2 | 2.000 | 0.564 | 1.570 / 54.5 | element 1, asphere |
| 3 | 7.154 | 0.34 | air | asphere |
| 4 | -19.506 | 0.232 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.204 | 0.087 | air | asphere |
| 6 | 13.896 | 0.611 | 1.570 / 54.5 | element 3, asphere |
| 7 | -2.170 | 0.54 | air | asphere |
| 8 | -0.920 | 0.27 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.255 | 0.03 | air | asphere |
| 10 | 2.666 | 0.6 | 1.535 / 55.7 | element 5, asphere |
| 11 | 22.952 | 0.2 | air | asphere |
| 12 | 1.574 | 0.435 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.939 | 0.6 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.98957 | -1.1744E-02 | -2.5264E-02 | 1.0621E-01 | -2.7766E-01 | 3.135E-01 | -1.452E-01 | 0 |
| 3 | 5 | -2.3122E-02 | -1.8217E-02 | -1.2955E-02 | -3.9843E-02 | 3.8144E-02 | -4.9757E-02 | 0 |
| 4 | -1 | -1.3629E-01 | -1.5385E-01 | 4.9216E-01 | -8.666E-01 | 7.0899E-01 | -2.9866E-01 | 0 |
| 5 | -29.959 | -4.4271E-02 | -6.8279E-02 | 1.354E-01 | -1.2884E-01 | 6.0404E-02 | -1.5945E-02 | 0 |
| 6 | -1 | -3.7049E-02 | 4.0192E-02 | -1.5958E-01 | 1.8969E-01 | -9.092E-02 | 1.6393E-02 | 0 |
| 7 | -4.0961 | -8.3924E-02 | 2.1319E-02 | 1.8398E-02 | -4.3668E-02 | 1.9817E-02 | 1.809E-03 | 0 |
| 8 | -1.7628 | 8.944E-02 | -8.7666E-02 | 1.3789E-01 | -1.0971E-01 | 4.4798E-02 | -7.9464E-03 | 0 |
| 9 | -1.4652 | -1.3627E-02 | 5.6016E-02 | -4.1123E-02 | 2.6258E-02 | -8.6298E-03 | 9.4345E-04 | 0 |
| 10 | -17.793 | 4.7091E-02 | -5.051E-02 | 1.1873E-03 | 8.245E-03 | -3.8202E-03 | 6.883E-04 | -4.1278E-05 |
| 11 | -28.349 | 1.4978E-01 | -1.3389E-01 | 5.1896E-02 | -1.2124E-02 | 1.6706E-03 | 1.1459E-04 | 2.4731E-06 |
| 12 | -9.2949 | -9.3775E-02 | -5.8337E-03 | 1.2558E-02 | -3.1319E-03 | 3.5791E-04 | -1.9551E-05 | 3.8474E-07 |
| 13 | -4.0403 | -8.3502E-02 | 2.1426E-02 | -3.3151E-03 | 3.3478E-04 | -2.6905E-05 | 1.8262E-06 | -5.7418E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 4 prints +1.2124E-02 for A10 of surface 11. The other embodiments have a negative number
  there, and with -1.2124E-02 the rays at 20 degrees meet within 3 micrometers instead of 190. So a
  minus sign is missing.
