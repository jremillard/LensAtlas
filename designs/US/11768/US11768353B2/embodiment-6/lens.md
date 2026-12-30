# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-6
- source: US11768353B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0792 | air | 0 in the patent, stop |
| 2 | 1.7024 | 0.7322 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 300 | 0.2992 | air | 2 in the patent, asphere |
| 4 | 6.8416 | 0.2381 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4218 | 0.2427 | air | 4 in the patent, asphere |
| 6 | 500 | 0.7956 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.6756 | 0.03 | air | 6 in the patent, asphere |
| 8 | 150 | 0.4138 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6771 | 0.5198 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3479 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2635 | -6.3505E-02 | 5.8543E-01 | -9.3963E+00 | 8.1346E+01 | -4.3303E+02 | 1.4269E+03 | -2.8331E+03 |
| 3 | 99 | -2.3233E-01 | 1.0021E+00 | -8.9911E+00 | 5.107E+01 | -1.8962E+02 | 4.5198E+02 | -6.5833E+02 |
| 4 | -98.1336 | -7.0028E-01 | 2.8386E+00 | -1.178E+01 | 2.6689E+01 | -8.2783E+00 | -1.0888E+02 | 2.8161E+02 |
| 5 | 4.405 | -8.4068E-01 | 3.3115E+00 | -1.2372E+01 | 3.3689E+01 | -6.5645E+01 | 9.1736E+01 | -8.6887E+01 |
| 6 | 99 | -3.3368E-01 | 4.1544E-01 | 1.359E+00 | -1.2652E+01 | 4.6138E+01 | -9.9497E+01 | 1.2746E+02 |
| 7 | -1.0407 | 6.8822E-01 | -2.5701E+00 | 8.9248E+00 | -2.2867E+01 | 4.0242E+01 | -4.6791E+01 | 3.3993E+01 |
| 8 | 99 | -5.8632E-01 | 1.102E+00 | -1.3159E+00 | 8.3695E-01 | -1.2201E-01 | -1.679E-01 | 1.1018E-01 |
| 9 | -5.3765 | -2.8967E-01 | 4.0352E-01 | -4.1097E-01 | 2.7599E-01 | -1.2184E-01 | 3.4865E-02 | -6.1823E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.1012E+03 | -1.4367E+03 |
| 3 | 5.2897E+02 | -1.7845E+02 |
| 4 | -3.0219E+02 | 1.2488E+02 |
| 5 | 4.9499E+01 | -1.2709E+01 |
| 6 | -8.8556E+01 | 2.5562E+01 |
| 7 | -1.3838E+01 | 2.3928E+00 |
| 8 | -2.7335E-02 | 2.5404E-03 |
| 9 | 6.1044E-04 | -2.5259E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.043 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
