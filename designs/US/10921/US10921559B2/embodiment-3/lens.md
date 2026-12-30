# Miniature camera lens, 5 elements, 4.14 mm, f/1.29

- lens: US10921559B2/embodiment-3
- source: US10921559B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 1.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.14 mm at f/1.29.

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
| 2 | 2.6094 | 0.6556 | 1.85 / 40.6 | 1 in the patent, element 1, asphere |
| 3 | 4.107 | 0.5188 | air | 2 in the patent, asphere |
| 4 | 6.5524 | 0.5027 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | 9.0771 | 0.4436 | air | 4 in the patent, asphere |
| 6 | 4.6886 | 0.425 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 3.4691 | 0.2965 | air | 6 in the patent, asphere |
| 8 | 3.489 | 0.7452 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -2.6224 | 0.6487 | air | 8 in the patent, asphere |
| 10 | -1.6348 | 0.484 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 43.1532 | 0.05 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5199 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3426 | 6.7247E-03 | 2.2076E-03 | -1.6798E-03 | 2.7553E-04 | 9.4448E-05 | -2.7914E-05 | -1.0213E-05 |
| 3 | 0 | -4.3739E-04 | -8.0688E-03 | 4.9547E-03 | -2.4407E-03 | 2.1139E-04 | 0 | 0 |
| 4 | 0 | -1.1094E-02 | -4.9746E-02 | 5.9116E-02 | -5.1933E-02 | 2.4005E-02 | -6.0692E-03 | 5.8357E-04 |
| 5 | 10.5835 | -3.7454E-02 | 2.7812E-02 | -4.6799E-02 | 3.2292E-02 | -1.4765E-02 | 3.7005E-03 | -3.8599E-04 |
| 6 | 0 | -1.1469E-01 | 1.2279E-01 | -1.0802E-01 | 5.6497E-02 | -1.6671E-02 | 1.8572E-03 | 0 |
| 7 | 0 | -1.71E-01 | 1.3112E-01 | -1.0245E-01 | 6.48E-02 | -3.6412E-02 | 1.6617E-02 | -5.1973E-03 |
| 8 | 0 | -9.515E-02 | 4.9101E-02 | -3.8285E-02 | 1.8194E-02 | -5.7016E-03 | 9.7146E-04 | -6.5586E-05 |
| 9 | 0.0413 | 1.7033E-02 | -1.7585E-03 | 1.7441E-04 | 8.4306E-05 | 1.4191E-05 | -3.5855E-06 | 0 |
| 10 | -1.1886 | 2.1305E-02 | 6.8609E-04 | -6.8622E-05 | -1.2713E-05 | 8.442E-07 | 0 | 0 |
| 11 | 0 | -3.7668E-03 | 2.0784E-03 | -7.7393E-04 | 9.2536E-05 | -4.7795E-06 | 8.7964E-08 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 9.0838E-04 | -6.3376E-05 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.082 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.08 mm and the patent prints 4.14. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  Table 19.
