# Miniature camera lens, 5 elements, 4.15 mm, f/1.3

- lens: US10921559B2/embodiment-5
- source: US10921559B2
- example: Embodiment 5, in text.md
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
| 1 | infinity | -0.45 | air | 0 in the patent, stop |
| 2 | 2.6218 | 0.6814 | 1.85 / 40.6 | 1 in the patent, element 1, asphere |
| 3 | 4.572 | 0.5665 | air | 2 in the patent, asphere |
| 4 | 10.6974 | 0.6048 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | 20.1878 | 0.3747 | air | 4 in the patent, asphere |
| 6 | -125 | 0.425 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 4.624 | 0.1015 | air | 6 in the patent, asphere |
| 8 | 2.9763 | 0.7529 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -2.3982 | 0.74 | air | 8 in the patent, asphere |
| 10 | -1.7241 | 0.4655 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 115.2872 | 0.0576 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.52 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2652 | 7.4481E-03 | 2.3695E-03 | -1.7102E-03 | 2.7989E-04 | 1.0517E-04 | -3.9246E-05 | -1.0213E-05 |
| 3 | 0 | 5.219E-04 | -7.0815E-03 | 4.6821E-03 | -2.6817E-03 | 2.8967E-04 | 0 | 0 |
| 4 | 0 | -8.5768E-03 | -5.2612E-02 | 5.9592E-02 | -5.1104E-02 | 2.3818E-02 | -6.0692E-03 | 5.8357E-04 |
| 5 | 49.9893 | 2.5316E-03 | -2.7855E-02 | 7.1619E-03 | 1.1733E-03 | -4.9855E-03 | 2.2091E-03 | -3.0307E-04 |
| 6 | 0 | 7.1424E-03 | -1.7246E-02 | 5.1E-04 | 7.9751E-03 | -6.149E-03 | 1.0345E-03 | 0 |
| 7 | 0 | -1.2877E-01 | 7.2443E-02 | -1.9044E-02 | -5.3987E-02 | 7.2132E-02 | -4.2531E-02 | 1.3307E-02 |
| 8 | 0 | -1.4253E-01 | 1.1735E-01 | -1.2129E-01 | 7.6677E-02 | -2.9575E-02 | 6.1109E-03 | -5.1182E-04 |
| 9 | -0.0714 | 2.7654E-02 | -3.965E-03 | 2.3058E-04 | 1.677E-04 | 2.2817E-05 | -6.9303E-06 | 0 |
| 10 | -1.1414 | 2.1215E-02 | 6.2763E-04 | -6.8766E-05 | -1.1805E-05 | 8.1047E-07 | 0 | 0 |
| 11 | 0 | -3.1837E-03 | 1.8511E-03 | -6.9582E-04 | 8.82E-05 | -5.0572E-06 | 1.0803E-07 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -2.1615E-03 | 1.4634E-04 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.084 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.089 mm and the patent prints 4.15. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  Table 19.
