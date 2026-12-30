# Camera lens, 6 elements, 4.57 mm, f/1.81

- lens: US11635588B2/table-11
- source: US11635588B2
- example: Table 11, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 1.81
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.57 mm at f/1.81, with a half field
of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5752 | air | 0 in the patent, stop |
| 2 | 1.6072 | 0.8137 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1741 | 0.1278 | air | 2 in the patent, asphere |
| 4 | 21.4708 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.9184 | 0.2608 | air | 4 in the patent, asphere |
| 6 | -333.3333 | 0.3211 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -33.118 | 0.1291 | air | 6 in the patent, asphere |
| 8 | 173.2063 | 0.2673 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.5167 | air | 8 in the patent, asphere |
| 10 | 16.4179 | 0.6506 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 31.0357 | 0.1544 | air | 10 in the patent, asphere |
| 12 | 3.5375 | 0.7724 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8103 | 0.4169 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4118 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0079 | -0.0050263 | 0.033461 | -0.092938 | 0.15159 | -0.13381 | 0.047352 | 0.012293 | -0.014791 | 0.0030526 |
| 3 | 0 | -0.033674 | 0.014209 | -0.11702 | 0.39637 | -0.77646 | 0.93089 | -0.67594 | 0.272 | -0.046432 |
| 4 | 30.2176 | -0.056826 | 0.083535 | -0.3065 | 1.1589 | -2.4714 | 3.1697 | -2.4325 | 1.032 | -0.18565 |
| 5 | 2.7171 | -0.014124 | 0.029423 | 0.16995 | -0.76358 | 2.2707 | -4.0835 | 4.3731 | -2.5768 | 0.65583 |
| 6 | -99 | -0.013417 | -0.28739 | 1.6391 | -6.348 | 15.143 | -22.712 | 20.859 | -10.729 | 2.3734 |
| 7 | 99 | -0.0040249 | -0.29192 | 1.1564 | -3.1936 | 5.5829 | -6.3542 | 4.5722 | -1.8847 | 0.33902 |
| 8 | 0 | -0.060643 | -0.22429 | 0.63448 | -1.0568 | 1.1147 | -0.77629 | 0.37421 | -0.11991 | 0.017903 |
| 9 | 0 | -0.028299 | -0.27118 | 0.68257 | -1.0022 | 0.94651 | -0.54737 | 0.18376 | -0.032467 | 0.0022893 |
| 10 | -72.7749 | 0.062862 | -0.090847 | -0.028835 | 0.12275 | -0.11924 | 0.060964 | -0.017567 | 0.0026873 | -0.00016958 |
| 11 | 81.4766 | 0.096394 | -0.11471 | 0.057029 | -0.016371 | 0.002008 | 0.00022758 | -0.00011156 | 1.4024e-05 | -6.1845e-07 |
| 12 | -0.6844 | -0.11902 | 0.01304 | 0.0034704 | -0.001249 | 0.00020285 | -2.3005e-05 | 1.8799e-06 | -9.4568e-08 | 2.0933e-09 |
| 13 | -1.0013 | -0.16814 | 0.07413 | -0.029544 | 0.0082045 | -0.0014843 | 0.00017071 | -1.1992e-05 | 4.6915e-07 | -7.8553e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A20 of its surface 2 as 0.046432; -0.046432 is used here, because only then real
  rays come to a focus.
