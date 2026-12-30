# Miniature camera lens, 7 elements, 5.17 mm, f/1.42

- lens: US11366289B2/embodiment-7
- source: US11366289B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 1.42
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.24 mm at f/1.42, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2369 | air | 0 in the patent, stop |
| 2 | 3.0716 | 0.3048 | 1.57 / 37.32 | 1 in the patent, element 1, asphere |
| 3 | 2.8729 | 0.2416 | air | 2 in the patent, asphere |
| 4 | 2.8314 | 0.7994 | 1.55 / 56.11 | 3 in the patent, element 2, asphere |
| 5 | 1000 | 0.05 | air | 4 in the patent, asphere |
| 6 | 2.6034 | 0.2485 | 1.68 / 19.25 | 5 in the patent, element 3, asphere |
| 7 | 1.9352 | 0.6784 | air | 6 in the patent, asphere |
| 8 | -121.778 | 1.0473 | 1.55 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -4.197 | 0.1471 | air | 8 in the patent, asphere |
| 10 | -2.0702 | 0.5304 | 1.68 / 19.25 | 9 in the patent, element 5, asphere |
| 11 | -3.1639 | 0.05 | air | 10 in the patent, asphere |
| 12 | 2.026 | 0.4971 | 1.55 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 2.743 | 0.7818 | air | 12 in the patent, asphere |
| 14 | 1.9674 | 0.4728 | 1.54 / 55.74 | 13 in the patent, element 7, asphere |
| 15 | 1.403 | 0.4038 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.17 | 15 in the patent |
| 17 | infinity | 0.8397 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.855 | -2.0444E-02 | -1.3646E-03 | -7.8171E-03 | 1.3865E-02 | -1.2026E-02 | 5.8821E-03 | -1.6473E-03 |
| 3 | -0.6991 | -3.6969E-02 | -9.82E-03 | -3.0701E-03 | 1.3274E-02 | -1.265E-02 | 6.65E-03 | -2.0068E-03 |
| 4 | -0.0084 | -8.0942E-03 | -1.0621E-02 | -1.9794E-03 | 6.7249E-03 | -6.4733E-03 | 3.7973E-03 | -1.2716E-03 |
| 5 | -99 | -1.3054E-02 | 2.2679E-02 | -3.8854E-02 | 3.0954E-02 | -1.5159E-02 | 4.9303E-03 | -1.0647E-03 |
| 6 | -0.0643 | -7.7057E-02 | 3.5752E-02 | -2.3332E-02 | 6.6533E-03 | 5.2028E-03 | -5.7182E-03 | 2.258E-03 |
| 7 | -0.0055 | -7.5084E-02 | 2.3249E-02 | -6.992E-03 | -2.2252E-03 | 4.6751E-03 | -2.9549E-03 | 8.9974E-04 |
| 8 | -99 | -1.2592E-02 | 1.1948E-02 | -2.8849E-02 | 3.6705E-02 | -2.9609E-02 | 1.5002E-02 | -4.6617E-03 |
| 9 | -1.3832 | -3.3754E-02 | 2.084E-02 | -1.236E-02 | -1.9145E-03 | 6.7905E-03 | -3.9563E-03 | 1.1191E-03 |
| 10 | -0.915 | 2.4676E-02 | 5.8128E-03 | -1.7988E-02 | 1.4953E-02 | -6.3538E-03 | 1.6511E-03 | -2.6755E-04 |
| 11 | -0.3794 | -1.5634E-02 | 1.0314E-02 | -3.4495E-03 | 1.7552E-03 | -7.6955E-04 | 2.2781E-04 | -4.0147E-05 |
| 12 | -1.6222 | -1.919E-02 | 1.4535E-03 | -1.8357E-03 | 1.4761E-04 | 1.4149E-04 | -5.5676E-05 | 8.7627E-06 |
| 13 | -1.2603 | 2.9957E-02 | -2.1893E-02 | 5.0649E-03 | -5.9048E-04 | 2.7925E-06 | 1.1044E-05 | -1.7281E-06 |
| 14 | -1.0099 | -1.4531E-01 | 4.0281E-02 | -9.327E-03 | 2.0106E-03 | -3.2584E-04 | 3.5032E-05 | -2.3704E-06 |
| 15 | -0.948 | -1.6515E-01 | 5.6715E-02 | -1.6748E-02 | 3.7133E-03 | -5.8058E-04 | 6.0481E-05 | -3.9265E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.4847E-04 | -1.5701E-05 |
| 3 | 3.2441E-04 | -2.1751E-05 |
| 4 | 2.2013E-04 | -1.5363E-05 |
| 5 | 1.3884E-04 | -8.2129E-06 |
| 6 | -4.2384E-04 | 3.1759E-05 |
| 7 | -1.2913E-04 | 6.3347E-06 |
| 8 | 8.1085E-04 | -6.0565E-05 |
| 9 | -1.6175E-04 | 9.5822E-06 |
| 10 | 2.4865E-05 | -1.0105E-06 |
| 11 | 3.89E-06 | -1.6435E-07 |
| 12 | -6.2601E-07 | 1.6605E-08 |
| 13 | 1.1366E-07 | -2.8128E-09 |
| 14 | 9.1981E-08 | -1.5591E-09 |
| 15 | 1.4232E-07 | -2.1879E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.0837 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.3 %
  short (5.173 instead of 5.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 5.239 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
