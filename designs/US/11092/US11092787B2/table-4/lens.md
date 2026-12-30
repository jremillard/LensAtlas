# Miniature camera lens, 6 elements, 1.33 mm, f/2.28

- lens: US11092787B2/table-4
- source: US11092787B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.28
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 6 elements and 8 aspheric surfaces. The focal length
is 1.33 mm at f/2.28, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.76000 | 0.55 | 1.729160 / 54.6735 | element 1 |
| 2 | 2.30000 | 1.332 | air |  |
| 3 | 10.85689 | 0.75 | 1.544100 / 56.0928 | element 2, asphere |
| 4 | 2.19861 | 1.206 | air | asphere |
| 5 | 16.22400 | 1.26 | 1.834805 / 42.7218 | element 3 |
| 6 | -3.24500 | 0.2 | air |  |
| 7 | 2.52520 | 1.163 | 1.544100 / 56.0928 | element 4, asphere |
| 8 | -1.16609 | 0.05 | air | asphere |
| 9 | -1.36748 | 0.53 | 1.651000 / 21.4851 | element 5, asphere |
| 10 | 18.02593 | 0.261 | air | asphere |
| 11 | 2.03453 | 0.622 | 1.544100 / 56.0928 | element 6, asphere |
| 12 | 2.28924 | 0.768958 | air | asphere |
| 13 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 14 | infinity | 0.343955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 7.726348 | 5.10462E-02 | -2.06773E-02 | 2.03725E-03 | -7.05481E-06 |
| 4 | 1.153969 | 1.09806E-01 | -3.60369E-02 | 5.69493E-03 | -3.70407E-03 |
| 7 | -0.15353 | -3.00304E-02 | -8.07299E-02 | 1.6662E-01 | -3.65327E-01 |
| 8 | 0.124392 | 6.6958E-02 | 2.24207E-02 | -9.99505E-02 | 7.43262E-02 |
| 9 | -5.248218 | -5.88396E-02 | 1.04213E-01 | -3.51254E-01 | 2.35933E-01 |
| 10 | -99 | 1.43695E-01 | 2.86292E-02 | -9.81307E-02 | 4.42852E-02 |
| 11 | -8.391231 | -3.80843E-02 | 6.97263E-03 | 1.12462E-02 | -7.29159E-03 |
| 12 | -0.648855 | -1.06385E-01 | 1.49738E-02 | 4.79863E-03 | -2.60948E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00736 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  8, 9, 10, 11, 12, 13, 14, 15.
