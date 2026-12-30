# Miniature camera lens, 3 elements, 3.78 mm

- lens: US7236314B2/embodiment-3
- source: US7236314B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Asia Optical Co., Inc. from the patent "Compact lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 3.78 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.288 | 1 | 1.5435 / 56.8 | element 1, asphere |
| 2 | 2.78 | 0.6 | air | asphere |
| 3 | -0.846 | 0.6 | 1.5854 / 30 | element 2, asphere |
| 4 | -1.345 | 0.1 | air | asphere |
| 5 | 4.7 | 1.65 | 1.7725 / 49.6 | element 3 |
| 6 | -18.262 | 1.325019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 4.6433642E-02 | 1.2094767E-01 | -1.8172774E-01 | 1.9330845E-01 | -6.8364527E-02 |
| 2 | -3.790165 | 2.3807305E-02 | 5.4151907E-01 | -3.3309773E+00 | 8.5279048E+00 | -8.7803566E+00 |
| 3 | 0.3034489 | 2.1638565E-01 | -7.7983017E-01 | 3.1740411E+00 | -3.3770628E+00 | 0 |
| 4 | -0.7088952 | 2.3401194E-02 | -7.603154E-02 | 1.6568863E-01 | -1.1878658E-01 | 2.4528829E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
