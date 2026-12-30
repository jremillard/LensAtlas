# Miniature camera lens, 4 elements, 2.7 mm, f/1.7

- lens: US11112589B2/table-1
- source: US11112589B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.7
- f_number: 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.7 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- F-number 1.7 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.27.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4684 | 0.4413 | 1.53 / 55.8 | element 1, asphere |
| 2 | 5.2459 | 0.0706 | air | asphere |
| 3 | infinity | 0.4499 | air | stop |
| 4 | -7.9090 | 0.235 | 1.53 / 55.8 | element 2, asphere |
| 5 | -8.0000 | 0.2257 | air | asphere |
| 6 | -0.8016 | 0.4164 | 1.62 / 23.5 | element 3, asphere |
| 7 | -0.7398 | 0.035 | air | asphere |
| 8 | 1.1271 | 0.3895 | 1.62 / 23.5 | element 4, asphere |
| 9 | 0.8630 | 0.6101 | air | asphere |
| 10 | infinity | 0.61 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.41125 | air |  |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3375 | 5.4245E-03 | -1.0041E-01 | 1.2427E+00 | -5.8561E+00 | 1.2857E+01 | -1.3611E+01 | 5.3755E+00 |
| 2 | 40.2114 | -6.2944E-02 | 2.0953E-02 | -1.661E+00 | 9.0631E+00 | -2.5445E+01 | 3.4154E+01 | -1.8264E+01 |
| 4 | 90.7449 | -1.5221E-01 | -7.4008E-01 | 1.6603E+00 | -5.4391E+00 | 1.4329E+01 | -2.6241E+01 | 2.037E+01 |
| 5 | -66.3022 | -3.0623E-02 | -2.1759E-01 | -2.0148E+00 | 8.9557E+00 | -1.7477E+01 | 1.6545E+01 | -5.901E+00 |
| 6 | -0.8436 | 7.213E-01 | -2.0229E+00 | 3.3343E+00 | -3.9645E+00 | 5.6109E+00 | -5.105E+00 | 1.7554E+00 |
| 7 | -2.7512 | -1.3583E-01 | -9.1099E-01 | 4.0056E+00 | -9.5078E+00 | 1.2635E+01 | -8.2627E+00 | 2.0973E+00 |
| 8 | -1.3795 | -4.6117E-01 | 4.6443E-01 | -3.8262E-01 | 2.2156E-01 | -8.1472E-02 | 1.6596E-02 | -1.396E-03 |
| 9 | -6.0289 | -1.0127E-01 | 2.2482E-02 | 1.1127E-02 | -1.7628E-02 | 8.9352E-03 | -2.2018E-03 | 2.1299E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.0725 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.4476 for the last distance. There the rays do not meet: they come together
  0.4113 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 55.8
  the focal length is 2.665 mm and the rays meet; with the printed ones it is 2.679 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
