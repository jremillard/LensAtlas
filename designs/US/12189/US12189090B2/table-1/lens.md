# Camera lens, 9 elements, 4.84 mm

- lens: US12189090B2/table-1
- source: US12189090B2
- example: Table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.88
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly". It
has 9 elements with 18 aspheric surfaces. The focal length is 4.84 mm, with a half field of 43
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3838 | air | 0 in the patent, stop |
| 2 | 2.2029 | 0.4861 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 3.2517 | 0.1406 | air | 2 in the patent, asphere |
| 4 | 4.2034 | 0.2617 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 14.7512 | 0.0347 | air | 4 in the patent, asphere |
| 6 | 4.2907 | 0.22 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 3.1241 | 0.3444 | air | 6 in the patent, asphere |
| 8 | -14.2465 | 0.3507 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.4461 | 0.041 | air | 8 in the patent, asphere |
| 10 | -10.5006 | 0.25 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 16.0605 | 0.0813 | air | 10 in the patent, asphere |
| 12 | -47.9656 | 0.8367 | 1.57 / 38 | 11 in the patent, element 6, asphere |
| 13 | -13.3946 | 0.2137 | air | 12 in the patent, asphere |
| 14 | 2.7986 | 0.6117 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | -6.0217 | 0.6898 | air | 14 in the patent, asphere |
| 16 | -2.7778 | 0.4 | 1.64 / 23.8 | 15 in the patent, element 8, asphere |
| 17 | -3.6393 | 0.1191 | air | 16 in the patent, asphere |
| 18 | -3.6386 | 0.6839 | 1.54 / 55.9 | 17 in the patent, element 9, asphere |
| 19 | 3.9239 | 0.3219 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.52 / 64.2 | 19 in the patent |
| 21 | infinity | 0.2031 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1597 | 1.5621E-02 | 6.4113E-03 | 1.4051E-03 | 3.4126E-04 | 7.8394E-05 | 2.8082E-05 | 5.1342E-06 |
| 3 | -0.232 | -8.7499E-02 | 4.6198E-03 | 2.4697E-03 | 2.1324E-04 | 2.0368E-04 | 1.072E-04 | 2.2388E-05 |
| 4 | -2.3575 | -9.9512E-02 | 9.4351E-03 | 5.1377E-03 | 5.632E-05 | 4.7158E-04 | 2.3886E-04 | 5.4293E-06 |
| 5 | -13.9199 | -2.2486E-02 | 5.2783E-03 | 2.4762E-03 | -1.3759E-04 | 7.9861E-04 | 9.1723E-05 | -1.5365E-05 |
| 6 | -3.1995 | -1.3426E-01 | -2.3081E-03 | -1.2854E-03 | -1.8103E-04 | 4.2668E-04 | -1.2404E-04 | -5.9827E-05 |
| 7 | -1.3457 | -1.4993E-01 | -3.1516E-03 | -7.1355E-04 | 1.0543E-04 | 1.4518E-04 | -3.8211E-05 | -2.2246E-05 |
| 8 | 96.1057 | -1.1529E-01 | -1.9114E-02 | 1.2378E-03 | 1.6617E-04 | 1.5727E-04 | 8.2549E-05 | 1.2244E-05 |
| 9 | 2.2851 | -1.643E-01 | -1.8607E-02 | 3.1624E-03 | -1.8153E-03 | 6.4111E-05 | 4.5563E-04 | 1.6046E-04 |
| 10 | 17.055 | -2.4182E-01 | 1.0563E-03 | -3.3211E-03 | -1.5809E-03 | 2.9361E-04 | 5.1107E-04 | 1.832E-04 |
| 11 | -30.8791 | -2.1753E-01 | 3.2494E-02 | -7.4913E-03 | -3.7217E-04 | 8.1461E-04 | 1.3288E-04 | 2.8045E-05 |
| 12 | -99 | -5.7629E-02 | 3.1178E-02 | -1.8477E-03 | -1.9788E-03 | 1.021E-03 | -1.6935E-04 | -8.1918E-05 |
| 13 | 27.9606 | -5.5437E-01 | 1.0451E-01 | 8.7004E-03 | 5.0675E-03 | 5.1972E-05 | -9.6926E-04 | -4.825E-04 |
| 14 | -5.7546 | -7.7268E-01 | -1.7454E-03 | 2.1984E-02 | 6.9357E-03 | 4.5433E-03 | -4.7851E-04 | -1.5756E-03 |
| 15 | -26.3703 | -7.9688E-02 | 8.467E-03 | 4.903E-02 | -2.7255E-02 | 7.0403E-03 | 2.4564E-03 | -7.4005E-04 |
| 16 | -0.9773 | 8.6774E-02 | 2.5856E-01 | -4.525E-02 | -1.747E-02 | 4.5592E-03 | 5.3323E-03 | -1.9327E-03 |
| 17 | -1.1542 | 2.3294E-01 | 2.0928E-01 | -4.7108E-02 | -1.1321E-02 | -8.8889E-04 | 2.8552E-03 | -2.0839E-03 |
| 18 | -1.0335 | 3.1769E-01 | 2.4566E-01 | -1.0429E-01 | -1.0282E-02 | 1.4216E-02 | -1.2574E-03 | 2.5288E-04 |
| 19 | -1.6868 | -2.0336E+00 | 3.3058E-01 | -1.2559E-01 | 7.8269E-03 | -1.5063E-02 | -3.5566E-03 | 3.166E-03 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 13 | -1.8583E-04 | 0 | 0 | 0 | 0 |
| 14 | -5.2523E-04 | 0 | 0 | 0 | 0 |
| 16 | -3.0962E-04 | 1.5297E-04 | -2.0173E-04 | -1.5756E-04 | 3.4468E-05 |
| 17 | -1.1067E-03 | 4.6807E-04 | 9.9139E-05 | -1.2561E-04 | -7.7025E-05 |
| 18 | -2.9839E-03 | 1.3518E-03 | -6.4322E-04 | -5.5321E-04 | -1.787E-04 |
| 19 | 5.197E-04 | 2.0259E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.2 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.679 mm and the patent prints 4.84. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- **Doubtful values:** with the printed aspheric terms real rays do not meet. The terms fall off so
  slowly with the power that they seem to be meant for a height divided by a normalization radius,
  but the patent tells none. The first-order values are not affected.
