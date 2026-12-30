# Miniature camera lens, 4 elements, 2.73 mm

- lens: US11768353B2/embodiment-1
- source: US11768353B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: not given
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.73 mm, with a half field of 40.9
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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.146 | air | 0 in the patent, stop |
| 2 | 1.4654 | 0.7466 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 240 | 0.1924 | air | 2 in the patent, asphere |
| 4 | -4.4202 | 0.2357 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -541.5728 | 0.2301 | air | 4 in the patent, asphere |
| 6 | -2.4093 | 0.7491 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7138 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.1811 | 0.4786 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.675 | 0.4184 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.489 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.125E-02 | -1.9449E-01 | 1.743E+00 | -1.0179E+01 | 2.6746E+01 | -6.485E-01 | -1.7396E+02 |
| 3 | 0 | -1.8317E-01 | -1.043E+00 | 1.2653E+01 | -1.0361E+02 | 5.0002E+02 | -1.4759E+03 | 2.6338E+03 |
| 4 | -43.842 | -4.118E-01 | 1.9413E-01 | -4.3117E+00 | 3.2612E+01 | -1.4647E+02 | 4.1262E+02 | -6.7359E+02 |
| 5 | -99 | -3.7143E-02 | -4.4712E-01 | 3.4963E+00 | -1.7213E+01 | 5.9529E+01 | -1.3492E+02 | 1.9225E+02 |
| 6 | 2.7366 | 1.4094E-01 | -2.9466E-01 | -2.9957E-01 | 5.5695E+00 | -2.1718E+01 | 4.8452E+01 | -6.8547E+01 |
| 7 | -0.9001 | 5.9356E-01 | -1.6599E+00 | 4.6257E+00 | -9.6537E+00 | 1.4121E+01 | -1.356E+01 | 8.2664E+00 |
| 8 | -23.8952 | -3.6287E-01 | 4.4986E-01 | -4.5568E-01 | 3.9587E-01 | -2.415E-01 | 9.4774E-02 | -2.2806E-02 |
| 9 | -4.9222 | -2.1672E-01 | 2.3025E-01 | -1.9984E-01 | 1.2529E-01 | -5.4682E-02 | 1.6039E-02 | -2.9883E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.8731E+02 | -2.7453E+02 |
| 3 | -2.6106E+03 | 1.1045E+03 |
| 4 | 5.7738E+02 | -1.9775E+02 |
| 5 | -1.5662E+02 | 5.5589E+01 |
| 6 | 5.7189E+01 | -2.1785E+01 |
| 7 | -2.9685E+00 | 4.8398E-01 |
| 8 | 3.0703E-03 | -1.7741E-04 |
| 9 | 3.173E-04 | -1.4555E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.035 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.708 mm and the patent prints 2.73. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
