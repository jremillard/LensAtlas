# Miniature camera lens, 6 elements, 4.12 mm, f/2.3

- lens: US8743482B1/embodiment-9
- source: US8743482B1
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.3
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.12 mm at f/2.3, with a
half field of 36.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.505 | 0.551 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.877 | 0.03 | air | asphere |
| 3 | infinity | 0.148 | air | stop |
| 4 | -3.198 | 0.233 | 1.64 / 23.3 | element 2, asphere |
| 5 | -33.765 | 0.214 | air | asphere |
| 6 | 2.756 | 0.427 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.252 | 0.381 | air | asphere |
| 8 | -5.904 | 0.474 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.281 | 0.247 | air | asphere |
| 10 | -1.621 | 0.293 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.59 | 0.191 | air | asphere |
| 12 | 3.045 | 0.796 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.322 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.011162 | -5.4259E-03 | 2.2173E-02 | -5.3259E-02 | -7.1276E-03 | 7.164E-02 | -7.8642E-02 | 0 |
| 2 | 3 | -3.7652E-02 | 6.9646E-03 | -7.6244E-02 | -1.3402E-02 | 4.6237E-02 | -2.0606E-02 | 0 |
| 4 | -26.513 | -1.3367E-02 | 1.3406E-01 | -8.7537E-02 | -1.16E-01 | 2.175E-01 | -6.9879E-02 | 0 |
| 5 | -1 | 5.5187E-02 | 1.1768E-01 | 3.1339E-02 | -1.9481E-01 | 2.4552E-01 | -6.3054E-02 | 0 |
| 6 | 1.8435 | -1.8003E-01 | 2.4336E-02 | 5.4633E-03 | -9.8192E-02 | 4.112E-02 | 1.0693E-03 | 0 |
| 7 | -2.0276 | -9.5362E-02 | -1.183E-02 | -3.6136E-02 | -8.7587E-03 | 1.043E-02 | -1.2422E-03 | 0 |
| 8 | 2.5807 | -1.281E-01 | 1.5793E-02 | 1.9166E-02 | -5.5433E-02 | -2.1938E-02 | 8.9848E-02 | -3.901E-02 |
| 9 | 2.8003 | -2.0372E-01 | 7.4086E-02 | -6.405E-04 | 2.0315E-02 | -4.7235E-03 | -2.7106E-03 | 2.4445E-04 |
| 10 | -4.7069 | -8.3621E-02 | -1.32E-01 | 1.9544E-01 | -5.6592E-02 | -1.2995E-02 | 4.4932E-03 | 4.1237E-04 |
| 11 | -0.58426 | 6.5929E-02 | -5.6587E-02 | 1.8889E-02 | 1.0177E-02 | -2.5217E-03 | -2.4691E-03 | 7.0593E-04 |
| 12 | -30 | -1.6203E-01 | 7.2428E-02 | -4.213E-02 | 2.0878E-02 | -5.873E-03 | 8.5372E-04 | -5.0213E-05 |
| 13 | -6.5276 | -6.8095E-02 | 2.6586E-02 | -9.2689E-03 | 2.3026E-03 | -3.825E-04 | 3.5624E-05 | -1.3307E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
