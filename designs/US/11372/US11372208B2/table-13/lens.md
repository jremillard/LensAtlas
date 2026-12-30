# Miniature camera lens, 5 elements, 5.48 mm

- lens: US11372208B2/table-13
- source: US11372208B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.48 mm, with a half field of 30.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.435 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4468 | 0.6411 | 1.55 / 56.1 | element 1, asphere |
| 2 | 16.9573 | 0.2419 | air | asphere |
| 3 | -5.2708 | 0.23 | 1.64 / 23.5 | element 2, asphere |
| 4 | 5.4463 | 0.3684 | air | asphere |
| 5 | 27.5825 | 0.2454 | 1.67 / 20.4 | element 3, asphere |
| 6 | -20.9651 | 1.1456 | air | asphere |
| 7 | 2.6105 | 0.3058 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.7377 | 0.5092 | air | asphere |
| 9 | 9.3133 | 0.6346 | 1.64 / 23.5 | element 5, asphere |
| 10 | 5.5519 | 0.098 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.5666 | 4.0041E-01 | -7.0749E-01 | 1.6547E+00 | -3.3189E+00 | 5.0945E+00 | -5.4596E+00 | 3.7986E+00 | -1.5318E+00 | 2.7199E-01 |
| 2 | 54.5977 | -6.4119E-03 | 6.5443E-02 | -3.1897E-01 | 1.1579E+00 | -2.7161E+00 | 4.0619E+00 | -3.7367E+00 | 1.9299E+00 | -4.2823E-01 |
| 3 | -0.4469 | 1.4802E-02 | 7.1979E-02 | 9.8156E-02 | -8.4583E-01 | 2.2316E+00 | -3.2583E+00 | 2.7343E+00 | -1.2101E+00 | 2.0754E-01 |
| 4 | -75.4275 | 6.456E-02 | 1.4448E-01 | -4.5426E-01 | 1.7448E+00 | -4.3049E+00 | 6.9228E+00 | -6.7009E+00 | 3.5536E+00 | -7.6807E-01 |
| 5 | 99 | -1.2953E-01 | 1.1317E-01 | -2.3798E-01 | 1.0348E+00 | -2.482E+00 | 4.0052E+00 | -4.0925E+00 | 2.3475E+00 | -5.7843E-01 |
| 6 | -99 | -8.4495E-02 | 1.3325E-01 | -2.9341E-01 | 8.5003E-01 | -1.3964E+00 | 1.5454E+00 | -1.1279E+00 | 4.9236E-01 | -1.0127E-01 |
| 7 | -4.3761 | -1.1744E-01 | -4.2185E-03 | -5.51E-03 | 1.4401E-02 | -7.3035E-03 | 4.108E-04 | 1.0007E-03 | -3.5066E-04 | 3.5649E-05 |
| 8 | -3.3809 | -7.1518E-02 | -3.1682E-03 | 4.3115E-03 | 4.8771E-03 | -5.9242E-03 | 2.6387E-03 | -6.1343E-04 | 7.5367E-05 | -3.92E-06 |
| 9 | -0.2454 | -7.0617E-02 | 4.8901E-02 | -2.3719E-02 | 8.4964E-03 | -2.4257E-03 | 5.118E-04 | -6.9877E-05 | 5.3706E-06 | -1.7602E-07 |
| 10 | -89.0653 | -4.1002E-02 | -1.555E-03 | 7.8805E-03 | -4.5865E-03 | 1.5902E-03 | -3.4679E-04 | 4.5494E-05 | -3.2388E-06 | 9.5452E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.179 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.479 mm and the rays meet; with
  the printed ones it is 5.314 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints A16 of surface 5, A20 of surface 2, A10 of surface 10, A6 of surface 7 without
  the minus sign. With it the rays meet over nearly the whole field, without it they do not.
