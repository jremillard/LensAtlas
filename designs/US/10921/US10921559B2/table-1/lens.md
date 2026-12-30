# Miniature camera lens, 5 elements, 4.15 mm, f/1.3

- lens: US10921559B2/table-1
- source: US10921559B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 1.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at f/1.3.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.436 | air | 0 in the patent, stop |
| 2 | 2.6553 | 0.6914 | 1.84 / 40.6 | 1 in the patent, element 1, asphere |
| 3 | 4.1813 | 0.506 | air | 2 in the patent, asphere |
| 4 | 6.9071 | 0.4935 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | 10.5342 | 0.4649 | air | 4 in the patent, asphere |
| 6 | 5.1666 | 0.425 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 3.57 | 0.2765 | air | 6 in the patent, asphere |
| 8 | 3.4455 | 0.7225 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -2.7417 | 0.7237 | air | 8 in the patent, asphere |
| 10 | -1.5672 | 0.4119 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -118.626 | 0.05 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5244 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3893 | 6.7023E-03 | 2.3208E-03 | -1.7264E-03 | 2.6033E-04 | 1.0806E-04 | -2.6534E-05 | -1.0213E-05 |
| 3 | 0 | -1.3894E-04 | -7.8632E-03 | 4.929E-03 | -2.4302E-03 | 2.0504E-04 | 0 | 0 |
| 4 | 0 | -8.362E-03 | -4.9907E-02 | 5.9183E-02 | -5.1623E-02 | 2.3988E-02 | -6.0692E-03 | 5.8357E-04 |
| 5 | 10.5843 | -2.9484E-02 | 1.708E-02 | -3.249E-02 | 2.24E-02 | -1.0689E-02 | 2.791E-03 | -3.0149E-04 |
| 6 | 0 | -1.157E-01 | 1.2672E-01 | -1.1433E-01 | 6.1601E-02 | -1.842E-02 | 2.0905E-03 | 0 |
| 7 | 0 | -1.5755E-01 | 7.7283E-02 | 8.3797E-03 | -6.1712E-02 | 4.6558E-02 | -1.5156E-02 | 1.7308E-03 |
| 8 | 0 | -8.9066E-02 | 4.1769E-02 | -3.2736E-02 | 1.753E-02 | -6.5927E-03 | 1.3509E-03 | -1.0931E-04 |
| 9 | 0.0437 | 1.6309E-02 | -2.0132E-03 | 1.536E-04 | 8.3524E-05 | 1.4589E-05 | -3.6784E-06 | 0 |
| 10 | -1.1277 | 2.137E-02 | 7.3852E-04 | -6.544E-05 | -1.2698E-05 | 8.2656E-07 | 0 | 0 |
| 11 | 0 | -3.8646E-03 | 2.3051E-03 | -7.9045E-04 | 9.1052E-05 | -4.7846E-06 | 9.5023E-08 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.3237E-04 | -3.0833E-05 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.041 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.128 mm and the patent prints 4.15. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  Table 19.
