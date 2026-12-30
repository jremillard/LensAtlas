# Miniature camera lens, 7 elements, 3.166 mm

- lens: US12164083B2/table-13
- source: US12164083B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.166
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 12 aspheric surfaces. The focal length is 3.166 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.114 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.098 | 0.55 | 1.592 / 67.02 | element 1, asphere |
| 2 | 2.064 | 1.787 | air | asphere |
| 3 | -2.514 | 0.979 | 1.6612 / 20.35 | element 2, asphere |
| 4 | -3.35 | 0.228 | air | asphere |
| 5 | infinity | -0.128 | air | stop |
| 6 | 8.613 | 1.4 | 1.755 / 52.3 | element 3 |
| 7 | -6.028 | 0.851 | air |  |
| 8 | 7.76 | 1.289 | 1.5365 / 55.91 | element 4, asphere |
| 9 | -7.041 | 0.228 | air | asphere |
| 10 | -4.861 | 0.539 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 6.197 | 0.128 | air | asphere |
| 12 | 6.833 | 1.553 | 1.5365 / 55.91 | element 6, asphere |
| 13 | -3.273 | 0.1 | air | asphere |
| 14 | 4.207 | 0.797 | 1.5365 / 55.91 | element 7, asphere |
| 15 | 3.166 | 1 | air | asphere |
| 16 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 17 | infinity | 0.889 | air |  |
| 18 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 19 | infinity | 0.011 | air |  |
| 20 | infinity | 0.001916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.3483E-03 | 1.8531E-05 | 0 | 0 |
| 2 | 0 | -2.7242E-03 | -4.6246E-04 | 0 | 0 |
| 3 | 0 | 1.5923E-03 | 1.3811E-03 | 0 | 0 |
| 4 | 0 | 2.3964E-03 | 5.2067E-04 | 0 | 0 |
| 8 | 0 | 2.0679E-03 | 1.5744E-04 | 5.2633E-05 | -2.5139E-05 |
| 9 | 0 | -5.5756E-03 | -4.8888E-04 | 3.6114E-04 | -3.894E-05 |
| 10 | 0 | -1.2112E-02 | 3.1724E-04 | 6.9229E-04 | -6.3864E-05 |
| 11 | 0 | -1.3503E-02 | 3.0251E-03 | -5.5277E-04 | 6.6208E-05 |
| 12 | 0 | -1.0109E-03 | 5.0109E-04 | -1.7585E-04 | 1.4231E-05 |
| 13 | 0 | 7.7453E-03 | 1.058E-03 | 5.5385E-05 | -4.7434E-06 |
| 14 | 0 | -3.1178E-02 | 8.1158E-04 | -4.3599E-05 | 1.5809E-05 |
| 15 | 0 | -4.0082E-02 | 1.8155E-03 | -7.9485E-05 | -2.3984E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.166 | mm | 0.0127 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
