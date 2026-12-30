# Miniature camera lens, 6 elements, 4.572 mm

- lens: US9606323B2/table-7
- source: US9606323B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.572
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens group
and electronic apparatus including the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.572 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.015 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.627 | 0.727 | 1.535 | element 1, asphere |
| 2 | -5.612 | 0.03 | air | asphere |
| 3 | -27.882 | 0.3 | 1.64 | element 2, asphere |
| 4 | 2.813 | 0.447 | air | asphere |
| 5 | -4.97 | 0.304 | 1.535 | element 3, asphere |
| 6 | -4.622 | 0.08 | air | asphere |
| 7 | -8.425 | 0.34 | 1.64 | element 4, asphere |
| 8 | -6.038 | 0.52 | air | asphere |
| 9 | -1.685 | 0.34 | 1.535 | element 5, asphere |
| 10 | -2.525 | 0.03 | air | asphere |
| 11 | 1.562 | 0.742 | 1.535 | element 6, asphere |
| 12 | 1.323 | 0.306 | air | asphere |
| 13 | infinity | 0.3 | 1.517 |  |
| 14 | infinity | 0.756 | air |  |
| 15 | infinity | -0.002456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0741 | -3.965E-03 | -3.83E-03 | -1.561E-02 | 1.7126E-02 | -1.4429E-02 |
| 2 | -66.2297 | 4.853E-02 | -3.182E-02 | -4.6034E-02 | -1.334E-03 | 2.8019E-02 |
| 3 | -99 | 7.2251E-02 | 1.5137E-02 | -7.1011E-02 | 1.1572E-02 | 3.928E-02 |
| 4 | -20.6147 | 1.04574E-01 | -1.581E-02 | 4.4899E-02 | -1.6522E-02 | -1.8792E-02 |
| 5 | 15.27987 | -1.05594E-01 | 7.7662E-02 | 6.818E-03 | -4.678E-03 | -1.5546E-02 |
| 6 | 7.779961 | -9.1696E-02 | 3.2247E-02 | 4.9058E-02 | -2.0148E-02 | -2.055E-02 |
| 7 | -35.9819 | -1.5217E-02 | -6.781E-02 | 4.0835E-02 | 6.372E-03 | -1.552E-02 |
| 8 | -99 | -1.759E-02 | -5.038E-02 | 3.4878E-02 | -1.6749E-02 | 1.2659E-02 |
| 9 | -27.1327 | 6.6776E-02 | -9.085E-02 | 2.1514E-02 | -1.0423E-02 | 6.811E-03 |
| 10 | -10.5358 | 1.29261E-01 | -1.0206E-01 | 2.2351E-02 | 9.75E-04 | -1.08E-03 |
| 11 | -17.8268 | -4.9192E-02 | 1.556E-03 | 1.573E-03 | -1.73E-04 | -2E-06 |
| 12 | -7.78179 | -3.8898E-02 | 6.454E-03 | -1.401E-03 | 2.14E-04 | -2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.572 | mm | 0.0183 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
