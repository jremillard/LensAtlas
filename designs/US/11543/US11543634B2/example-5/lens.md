# Miniature camera lens, 7 elements, 6.16 mm, f/1.87

- lens: US11543634B2/example-5
- source: US11543634B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.87
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.87, with a
half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8967 | air | 0 in the patent, stop |
| 2 | 1.8697 | 1.2642 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.3098 | 0.0323 | air | 2 in the patent, asphere |
| 4 | 134.8342 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.2085 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.5 | 0.24 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.3 | 0.4208 | air | 6 in the patent, asphere |
| 8 | 8.9201 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.51 | 0.4337 | air | 8 in the patent, asphere |
| 10 | 489.1238 | 0.3767 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -10.1881 | 0.7097 | air | 10 in the patent, asphere |
| 12 | 4.5229 | 0.24 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.7189 | 0.5382 | air | 12 in the patent, asphere |
| 14 | -4.2172 | 0.3843 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 62.4423 | 0.392 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2981 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0067 | -1.8426E-03 | -3.7398E-03 | 7.7284E-03 | -1.1593E-02 | 1.0242E-02 | -5.6101E-03 | 1.8333E-03 |
| 3 | -4.9012 | -2.2675E-02 | 4.0823E-02 | -2.8643E-02 | 7.5233E-03 | 6.7177E-03 | -8.2625E-03 | 3.946E-03 |
| 4 | -99 | -3.2909E-02 | 2.3761E-02 | 4.8273E-03 | -4.2969E-02 | 6.5402E-02 | -5.0834E-02 | 2.2052E-02 |
| 5 | 0.4289 | -1.5837E-01 | 2.1438E-01 | -5.2221E-01 | 8.0163E-01 | -6.9459E-01 | 3.4597E-01 | -9.4257E-02 |
| 6 | 0.0596 | -1.9522E-01 | 2.7022E-01 | -6.1983E-01 | 9.5523E-01 | -8.2685E-01 | 3.818E-01 | -7.3562E-02 |
| 7 | -1.1538 | -2.6399E-02 | 1.1721E-01 | -3.3394E-01 | 1.0303E+00 | -1.9668E+00 | 2.4315E+00 | -1.9047E+00 |
| 8 | -13.6631 | -2.6949E-02 | 3.6528E-02 | 2.2641E-01 | -6.8072E-01 | 1.2611E+00 | -1.4516E+00 | 9.9105E-01 |
| 9 | -4.5624 | -5.9357E-02 | 6.5312E-02 | 9.3549E-02 | -3.6098E-01 | 7.897E-01 | -1.0812E+00 | 9.0468E-01 |
| 10 | 99 | -9.822E-02 | -2.2407E-01 | 1.2623E+00 | -4.4618E+00 | 9.7171E+00 | -1.3277E+01 | 1.1056E+01 |
| 11 | 44.6561 | -8.9941E-02 | -5.0241E-02 | 2.8271E-01 | -8.6358E-01 | 1.5563E+00 | -1.7225E+00 | 1.148E+00 |
| 12 | -51.497 | -1.7441E-01 | 1.4886E-01 | -4.2279E-01 | 6.525E-01 | -6.6124E-01 | 4.352E-01 | -1.7255E-01 |
| 13 | -86.4871 | -9.4953E-02 | -2.4744E-02 | -3.7765E-02 | 9.3595E-02 | -1.0104E-01 | 6.6373E-02 | -2.4621E-02 |
| 14 | 2.3477 | -3.4411E-01 | 4.9537E-01 | -5.3947E-01 | 4.2605E-01 | -2.2522E-01 | 7.6859E-02 | -1.6185E-02 |
| 15 | 1.1701 | -3.4829E-01 | 4.154E-01 | -3.9614E-01 | 2.7737E-01 | -1.323E-01 | 4.1086E-02 | -7.9327E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.2905E-04 | 2.4234E-05 |
| 3 | -9.304E-04 | 8.9145E-05 |
| 4 | -5.0927E-03 | 4.8945E-04 |
| 5 | 1.1531E-02 | -2.4164E-04 |
| 6 | -3.9925E-03 | 2.5312E-03 |
| 7 | 8.5629E-01 | -1.6627E-01 |
| 8 | -3.6402E-01 | 5.582E-02 |
| 9 | -4.3218E-01 | 9.3044E-02 |
| 10 | -5.1397E+00 | 1.0207E+00 |
| 11 | -4.2525E-01 | 6.7507E-02 |
| 12 | 3.7086E-02 | -3.3094E-03 |
| 13 | 4.6925E-03 | -3.5834E-04 |
| 14 | 1.9103E-03 | -9.6685E-05 |
| 15 | 8.6457E-04 | -4.0556E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.123 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.6 %
  short (6.142 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.243 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
