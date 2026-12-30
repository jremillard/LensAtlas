# Miniature camera lens, 6 elements, 4.51 mm, f/2.05

- lens: US10996440B2/table-11
- source: US10996440B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 2.05
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.51 mm at f/2.05, with a half field
of 42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.352 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7069 | 0.6621 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.9584 | 0.0464 | air | asphere |
| 3 | 6.4618 | 0.2378 | 1.65 / 23.5 | element 2, asphere |
| 4 | 3.8904 | 0.4277 | air | asphere |
| 5 | 32.3670 | 0.3799 | 1.55 / 56.1 | element 3, asphere |
| 6 | -9.5473 | 0.3498 | air | asphere |
| 7 | -1.3875 | 0.3625 | 1.65 / 23.5 | element 4, asphere |
| 8 | -1.9348 | 0.0524 | air | asphere |
| 9 | 3.1571 | 0.5 | 1.55 / 56.1 | element 5, asphere |
| 10 | 35.3741 | 0.7153 | air | asphere |
| 11 | 5.6136 | 0.4023 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.8202 | 0.5954 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5057 | 3.1794E-02 | 3.843E-02 | -1.1667E-01 | 1.9111E-01 | -1.812E-01 | 8.8366E-02 | -2.0393E-02 |
| 2 | -10.0347 | -1.3244E-01 | -1.3141E-01 | 8.4616E-01 | -1.4606E+00 | 1.2455E+00 | -5.4402E-01 | 9.5591E-02 |
| 3 | -10.024 | -1.5457E-01 | -1.0409E-01 | 1.0589E+00 | -1.9127E+00 | 1.6802E+00 | -7.2659E-01 | 1.21E-01 |
| 4 | -1 | -4.3233E-02 | 5.7574E-02 | 7.028E-02 | 1.5539E-01 | -6.6806E-01 | 7.4842E-01 | -2.7071E-01 |
| 5 | -10.0275 | -6.6965E-02 | -6.4048E-03 | -2.5863E-01 | 7.646E-01 | -1.0981E+00 | 8.0744E-01 | -2.235E-01 |
| 6 | -10.0287 | -5.836E-02 | 1.2433E-01 | -5.3344E-01 | 8.0871E-01 | -6.758E-01 | 3.2202E-01 | -6.2472E-02 |
| 7 | -5.6796 | -1.2268E-01 | 4.5063E-01 | -9.7645E-01 | 1.016E+00 | -5.3035E-01 | 1.3711E-01 | -1.5051E-02 |
| 8 | -7.4813 | -1.018E-01 | 2.2883E-01 | -4.022E-01 | 3.7282E-01 | -1.7368E-01 | 3.9575E-02 | -3.5454E-03 |
| 9 | -33.283 | 9.4397E-02 | -1.804E-01 | 1.0599E-01 | -3.3285E-02 | 3.7876E-03 | 4.0503E-04 | -8.9297E-05 |
| 10 | -10.0312 | 9.7271E-02 | -1.5293E-01 | 8.8329E-02 | -3.1456E-02 | 6.6922E-03 | -7.7307E-04 | 3.7673E-05 |
| 11 | -3.1763 | -1.1928E-01 | -1.1183E-02 | 1.5941E-02 | -3.7453E-03 | 4.1491E-04 | -2.2877E-05 | 5.0628E-07 |
| 12 | -2.6068 | -1.355E-01 | 4.2917E-02 | -1.1355E-02 | 2.2629E-03 | -2.8786E-04 | 1.9679E-05 | -5.3412E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.0447 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5 the focal length is 4.524 mm and the rays meet; with the printed ones it is
  4.472 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
