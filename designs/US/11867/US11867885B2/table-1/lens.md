# Camera lens, 7 elements, 4.581 mm, f/1.77

- lens: US11867885B2/table-1
- source: US11867885B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.581
- f_number: 1.77
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.581 mm at f/1.77, with a half field of
39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.0125 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.835227134 | 0.757 | 1.546 / 56.114 | element 1, asphere |
| 2 | 14.02910742 | 0.025 | air | , asphere |
| 3 | 5.338657962 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 2.869255055 | 0.359 | air | asphere |
| 5 | 20.47879001 | 0.412 | 1.546 / 56.114 | element 3, asphere |
| 6 | 96.0386119 | 0.18 | air | asphere |
| 7 | 14.00757029 | 0.272 | 1.667 / 20.353 | element 4 |
| 8 | 11.55923716 | 0.368 | air |  |
| 9 | -4.493364206 | 0.473 | 1.546 / 56.114 | element 5 |
| 10 | -1.582976522 | 0.025 | air |  |
| 11 | -4.42065593 | 0.576 | 1.546 / 56.114 | element 6 |
| 12 | -3.376062752 | 0.354 | air |  |
| 13 | -4.39306147 | 0.45 | 1.546 / 56.114 | element 7 |
| 14 | 2.200566162 | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.9746335483 | 2.26590833329E-02 | -2.00584194165E-02 | 8.97737510813E-02 | -1.79987385104E-01 | 2.02393547049E-01 | -1.30506114114E-01 | 4.46081708797E-02 |
| 2 | 1.72655517695 | -1.43688087534E-01 | 4.45086191981E-01 | -7.67984276682E-01 | 8.30297202726E-01 | -5.76237844585E-01 | 2.48953403578E-01 | -6.11205895671E-02 |
| 3 | 4.31810409724 | -1.94617508813E-01 | 5.46498848177E-01 | -9.80213366239E-01 | 1.2092598553E+00 | -1.00043413728E+00 | 5.37707068097E-01 | -1.67200911306E-01 |
| 4 | -1.81830069295 | -7.3253489008E-02 | 1.98592465423E-01 | -3.99195865263E-01 | 6.62569122574E-01 | 0 | 0 | 0 |
| 5 | -1 | -4.33693517641E-02 | -2.82893475798E-02 | 1.41019972102E-01 | -3.7642455344E-01 | 0 | 0 | 0 |
| 6 | -1 | -1.1831159794E-01 | 1.25800277353E-01 | -2.60730544745E-01 | 3.8164987792E-01 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | -6.36344910137E-03 |
| 2 | 6.4150292994E-03 |
| 3 | 2.23872174719E-02 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5814 | mm | 0.0183 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
