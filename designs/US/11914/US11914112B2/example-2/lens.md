# Miniature camera lens, 6 elements, 4.7 mm, f/1.6

- lens: US11914112B2/example-2
- source: US11914112B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 1.6
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.7 mm at f/1.6, with a half field of 39.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3524 | air | stop |
| 2 | 2.0674 | 0.5045 | 1.544 / 55.86 | element 1, asphere |
| 3 | 2.9374 | 0.113 | air | asphere |
| 4 | 2.8071 | 0.7373 | 1.544 / 55.86 | element 2, asphere |
| 5 | -52.6640 | 0.03 | air | asphere |
| 6 | -60.9003 | 0.22 | 1.661 / 20.37 | element 3, asphere |
| 7 | 5.0627 | 0.4047 | air | asphere |
| 8 | 5.2832 | 0.3179 | 1.661 / 20.37 | element 4, asphere |
| 9 | 7.1213 | 0.4798 | air | asphere |
| 10 | -8.2952 | 0.4207 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.4892 | 0.0418 | air | asphere |
| 12 | infinity | 0.45 | 1.661 / 20.37 | filter or cover glass, asphere |
| 13 | infinity | 0.3023 | air | asphere |
| 14 | 19.1625 | 0.5019 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.8388 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.9580707 | -7.200435E-03 | 1.152181E-02 | -6.548781E-02 | 1.078279E-01 | -1.031794E-01 | 5.352817E-02 | -1.391757E-02 | 1.427651E-03 |
| 3 | -19.09178 | 2.659394E-02 | -1.294839E-01 | 1.186074E-01 | -7.019291E-02 | 3.174137E-02 | -8.775957E-03 | 1.113891E-03 | -3.726743E-05 |
| 4 | -13.65274 | 3.034051E-02 | -9.9054954E-02 | 9.345235E-02 | -5.912249E-02 | 5.038425E-02 | -2.933541E-02 | 8.331981E-03 | -9.333881E-04 |
| 5 | 0 | -5.800264E-02 | 9.677413E-02 | -1.269774E-01 | 8.203502E-02 | -2.374724E-02 | 1.564758E-03 | 4.244397E-04 | -4.368357E-05 |
| 6 | 0 | -5.518434E-02 | 1.498392E-01 | -1.565356E-01 | 4.369018E-02 | 3.195554E-02 | -2.455459E-02 | 5.564787E-03 | -3.112535E-04 |
| 7 | 0.2105741 | -2.817836E-02 | 1.366848E-01 | -2.451886E-01 | 3.568439E-01 | -3.977382E-01 | 2.888818E-01 | -1.156603E-01 | 1.954657E-02 |
| 8 | 0.03161382 | -9.753322E-02 | 6.960057E-02 | -1.28626E-01 | 1.523507E-01 | -1.061331E-01 | 3.671528E-02 | -5.008132E-03 | 0 |
| 9 | -0.0923178 | -8.011058E-02 | 3.53951E-02 | -6.895453E-02 | 6.544926E-02 | -3.211871E-02 | 6.270797E-03 | 0 | 0 |
| 10 | 3.426384 | -2.058606E-02 | 9.769552E-02 | -1.249977E-01 | 5.410417E-02 | -4.244888E-03 | -3.649255E-03 | 8.085585E-04 | 0 |
| 11 | -7.236685 | -9.063188E-03 | 1.21527E-01 | -2.025406E-01 | 1.338222E-01 | -4.455736E-02 | 7.504716E-03 | -5.111007E-04 | 0 |
| 12 | 0 | 7.061786E-02 | -4.643905E-02 | -4.57853E-02 | 4.376388E-02 | -1.50448E-02 | 2.448059E-03 | -1.567757E-04 | 0 |
| 13 | 0 | 6.85764E-02 | -7.870465E-02 | 2.562325E-02 | -3.921524E-03 | 2.827886E-04 | -7.171536E-06 | 0 | 0 |
| 14 | 4.150653 | -1.389258E-01 | 2.70187E-02 | 3.247314E-03 | -1.828925E-03 | 2.687084E-04 | -1.776931E-05 | 4.526186E-07 | 0 |
| 15 | -8.334059 | -8.095648E-02 | 2.585246E-02 | -5.743295E-03 | 9.456667E-04 | -1.152405E-04 | 8.421342E-06 | -2.558774E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.0188 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
- Field: the patent also prints the image height 3.93 mm.
