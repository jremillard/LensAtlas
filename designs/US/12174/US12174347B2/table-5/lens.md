# Miniature camera lens, 6 elements, 3.06 mm, f/2.12

- lens: US12174347B2/table-5
- source: US12174347B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.06
- f_number: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.06 mm at f/2.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.2093 behind surface 1, as printed in the patent.
- F-number 2.12 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.53.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3622 | 0.3636 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.8463 | 0.2959 | air | asphere |
| 3 | -25.3136 | 0.3637 | 1.55 / 56.1 | element 2, asphere |
| 4 | -3.6368 | 0.04 | air | asphere |
| 5 | -6.8264 | 0.215 | 1.68 / 19.2 | element 3, asphere |
| 6 | -11.6163 | 0.1196 | air | asphere |
| 7 | -20.6547 | 0.215 | 1.67 / 20.4 | element 4, asphere |
| 8 | 7.2181 | 0.2249 | air | asphere |
| 9 | -2.8959 | 0.73 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.8080 | 0.1912 | air | asphere |
| 11 | 3.0680 | 0.4342 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.7263 | 0.5817 | air | asphere |
| 13 | infinity | 0.2165 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.0649 | 9.3427E-02 | 3.3806E+00 | -8.1017E+01 | 1.2125E+03 | -1.2078E+04 | 8.3264E+04 | -4.0693E+05 | 1.4276E+06 | -3.6007E+06 |
| 2 | 8.3517 | -4.0551E-02 | 4.4995E-01 | -1.3846E+01 | 2.1845E+02 | -2.1706E+03 | 1.4091E+04 | -6.0668E+04 | 1.7026E+05 | -2.8667E+05 |
| 3 | -80.5631 | -1.3637E-01 | 3.9428E-01 | -5.6206E+00 | 3.9991E+01 | -1.9456E+02 | 6.4244E+02 | -1.4327E+03 | 2.0665E+03 | -1.7504E+03 |
| 4 | 0 | 1.7093E-01 | -6.9503E+00 | 6.4608E+01 | -3.7001E+02 | 1.0324E+03 | 1.26E+03 | -2.3464E+04 | 1.0063E+05 | -2.4505E+05 |
| 5 | 0 | 3.4161E-01 | -5.837E+00 | 2.5318E+01 | 1.1241E+02 | -2.6156E+03 | 2.0005E+04 | -9.2026E+04 | 2.8383E+05 | -6.0698E+05 |
| 6 | 49.8187 | 5.4891E-01 | -6.4279E+00 | 4.7052E+01 | -2.5131E+02 | 9.5357E+02 | -2.5944E+03 | 5.0754E+03 | -7.0818E+03 | 6.8746E+03 |
| 7 | -99 | 2.3838E-01 | -5.795E+00 | 3.5574E+01 | -1.3982E+02 | 3.7283E+02 | -6.9029E+02 | 8.8371E+02 | -7.5844E+02 | 4.1112E+02 |
| 8 | 0 | 1.3462E-02 | -2.5614E+00 | 9.7996E+00 | -1.23E+01 | -4.2555E+01 | 2.5046E+02 | -6.4019E+02 | 1.0318E+03 | -1.1302E+03 |
| 9 | 0 | 9.3843E-02 | -7.8766E-01 | 3.4643E-01 | 4.6802E+00 | -1.3446E+01 | 1.8209E+01 | -1.4519E+01 | 7.2052E+00 | -2.1793E+00 |
| 10 | -1 | 2.59E-01 | -5.2882E-01 | 9.1082E-01 | -3.0622E+00 | 1.1207E+01 | -2.7382E+01 | 4.4544E+01 | -4.9741E+01 | 3.8658E+01 |
| 11 | -98.9969 | -1.0909E-01 | -3.4221E-01 | 1.032E+00 | -1.3846E+00 | 1.1219E+00 | -5.8856E-01 | 1.9854E-01 | -3.8211E-02 | 1.3542E-03 |
| 12 | -4.2495 | -2.1139E-01 | 2.3808E-01 | -2.1567E-01 | 1.5899E-01 | -9.4724E-02 | 4.3998E-02 | -1.5519E-02 | 4.0998E-03 | -8.0248E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0471 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.545 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 3.062 mm
  and the rays meet; with the printed ones it is 3.02 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent prints the aspheric terms only up to A20, although they still grow at that power. The
  faces are right to about 0.35 mm from the axis, half of the aperture; outside of that the printed
  terms give no usable face, and the higher ones are not in the text.
