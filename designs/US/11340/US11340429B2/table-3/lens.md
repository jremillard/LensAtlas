# Miniature camera lens, 7 elements, 4.597 mm, f/2.18

- lens: US11340429B2/table-3
- source: US11340429B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.597
- f_number: 2.18
- half_field_deg: 38.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 8 aspheric surfaces. The focal length is 4.597 mm at f/2.18, with a
half field of 38.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0195 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.282 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.811666116 | 0.753 | 1.546 / 56.114 | element 1, asphere |
| 2 | 8.567964093 | 0.039 | air | , asphere |
| 3 | 4.807809182 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 2.835474544 | 0.336 | air | asphere |
| 5 | 21.41477021 | 0.413 | 1.546 / 56.114 | element 3, asphere |
| 6 | -4820.375294 | 0.176 | air | asphere |
| 7 | 20.04744427 | 0.27 | 1.644 / 23.517 | element 4, asphere |
| 8 | 24.61319945 | 0.41 | air | asphere |
| 9 | -3.844055746 | 0.46 | 1.546 / 56.114 | element 5 |
| 10 | -1.498745551 | 0.025 | air |  |
| 11 | -3.160706118 | 0.614 | 1.546 / 56.114 | element 6 |
| 12 | -2.323565574 | 0.349 | air |  |
| 13 | -3.433913747 | 0.45 | 1.546 / 56.114 | element 7 |
| 14 | 2.214835828 | 0.166 | air |  |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.974633548301 | 2.26590833329E-02 | -2.00584194165E-02 | 8.97737510813E-02 | -1.79987385104E-01 | 2.02393547049E-01 | -1.30506114114E-01 | 4.46081708797E-02 |
| 2 | 2.72655517695 | -1.43688087534E-01 | 4.45086191981E-01 | -7.67984276682E-01 | 8.30297202726E-01 | -5.76237844585E-01 | 2.48953403578E-01 | -6.11205895671E-02 |
| 3 | 5.31810409724 | -1.94617508813E-01 | 5.46498848177E-01 | -9.80213366239E-01 | 1.2092598553E+00 | -1.00043413728E+00 | 5.37707068097E-01 | -1.67200911306E-01 |
| 4 | -0.818300692946 | -7.3253489008E-02 | 1.98592465423E-01 | -3.99195865263E-01 | 6.62569122574E-01 | -7.34632516316E-01 | 5.12678849902E-01 | -1.93384868435E-01 |
| 5 | 0 | -4.33693517641E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.1831159794E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -7.5000139201 | -2.08292663318E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -43.3425266096 | -1.43367692122E-01 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | -6.36344910137E-03 |
| 2 | 6.4150292994E-03 |
| 3 | 2.23872174719E-02 |
| 4 | 3.01207393076E-02 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5971 | mm | 0.0184 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
