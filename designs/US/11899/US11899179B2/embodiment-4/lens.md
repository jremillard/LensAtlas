# Miniature camera lens, 6 elements, 4.08 mm

- lens: US11899179B2/embodiment-4
- source: US11899179B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.2493 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.3224 | 2.558 | 1.54 / 55.6 | element 1, asphere |
| 2 | 4.0336 | 3.7542 | air | asphere |
| 3 | 4.4018 | 1.5475 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.9345 | 1.1912 | air | asphere |
| 5 | 11.7877 | 2.0504 | 1.55 / 56.1 | element 3, asphere |
| 6 | -7.2568 | 0.7715 | air | asphere |
| 7 | 10.4954 | 2.6521 | 1.51 / 68 | element 4, asphere |
| 8 | -4.214 | 0.05 | air | asphere |
| 9 | -4.1262 | 0.8 | 1.67 / 20.3 | element 5, asphere |
| 10 | -19.5362 | 1.2628 | air | asphere |
| 11 | 4.107 | 2.8363 | 1.54 / 55.6 | element 6, asphere |
| 12 | 4.3959 | 0.7945 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 64.2 |  |
| 14 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90.9472 | 9.4506E-04 | -3.2852E-05 | 7.0288E-07 | -9.1808E-09 | 7.1883E-11 | -3.1158E-13 | 5.7654E-16 |
| 2 | -0.8441 | 3.8066E-03 | -2.1252E-04 | 4.2955E-05 | -5.636E-06 | 3.7487E-07 | -8.6589E-09 | 1.6045E-11 |
| 3 | 0.9651 | 1.4136E-03 | 2.8679E-04 | -9.6595E-05 | 3.3498E-05 | -6.4579E-06 | 7.5206E-07 | -4.443E-08 |
| 4 | -0.5391 | 1.1887E-02 | 1.2398E-03 | 2.9969E-04 | -2.0588E-04 | 1.5928E-04 | -4.5209E-05 | 4.7006E-06 |
| 5 | 25.9744 | 5.5911E-04 | 5.1932E-03 | -1.079E-02 | 1.2795E-02 | -8.2466E-03 | 2.7072E-03 | -3.5045E-04 |
| 6 | -1.4279 | -4.031E-03 | 1.1525E-03 | -3.5377E-04 | 9.0504E-05 | -9.7804E-06 | 1.889E-07 | 8.3816E-08 |
| 7 | 0.8259 | -4.3623E-03 | 9.5241E-04 | -1.5486E-04 | 1.8924E-05 | -1.7454E-06 | 1.0931E-07 | -3.3404E-09 |
| 8 | -0.0093 | -1.1761E-02 | 3.3769E-03 | -5.1454E-04 | 2.8714E-05 | 9.0684E-07 | -1.6476E-07 | 4.9533E-09 |
| 9 | -2.0868 | -7.8053E-03 | 2.148E-03 | -3.8418E-04 | 3.9352E-06 | 3.8954E-06 | -3.6354E-07 | 1.1212E-08 |
| 10 | -73.2634 | -5.5604E-03 | 1.7178E-03 | -3.1075E-04 | 3.0369E-05 | -1.6766E-06 | 4.9781E-08 | -6.1178E-10 |
| 11 | -0.7297 | -1.4559E-02 | 1.3501E-03 | -1.0958E-04 | 5.902E-06 | -1.9044E-07 | 3.3056E-09 | -2.3628E-11 |
| 12 | -0.6597 | -1.1035E-02 | 9.2674E-04 | -5.8152E-05 | 2.1984E-06 | -4.902E-08 | 5.8159E-10 | -2.8287E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
