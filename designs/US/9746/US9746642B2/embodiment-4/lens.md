# Miniature camera lens, 5 elements, 3.898 mm

- lens: US9746642B2/embodiment-4
- source: US9746642B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.898
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 3.898 mm.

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
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.7298 | 0.65 | 1.5441 / 56 | element 1, asphere |
| 3 | -5.6536 | 0.0858 | air | asphere |
| 4 | infinity | 0.24 | 1.6504 / 21.5 | element 2 |
| 5 | 2.7966 | 0.296 | air | asphere |
| 6 | -7.738 | 0.3657 | 1.5441 / 56 | element 3, asphere |
| 7 | -2.9529 | 0.2025 | air | asphere |
| 8 | -1.8118 | 0.36 | 1.6504 / 21.5 | element 4, asphere |
| 9 | -2.1093 | 0.6028 | air | asphere |
| 10 | 2.11 | 0.7352 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.2817 | 0.2669 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64 |  |
| 13 | infinity | 0.6738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.28107 | -9.8053E-03 | 1.859E-02 | -1.104E-01 | 1.3534E-01 | -1.0474E-01 | 1.8653E-02 |
| 3 | -80.06 | -5.7905E-03 | -4.7169E-02 | -2.4152E-02 | 5.7792E-02 | -8.8765E-02 | 4.7504E-02 |
| 5 | -21.504 | 2.6715E-02 | -4.4302E-02 | 6.7033E-02 | -2.4101E-02 | -4.1691E-02 | -8.2438E-03 |
| 6 | 70.189 | -6.9953E-02 | -8.5577E-02 | 1.8094E-01 | -5.7259E-05 | 8.7223E-03 | -3.6852E-02 |
| 7 | -60.005 | -7.4399E-02 | -2.6116E-02 | 5.2296E-02 | -4.9755E-02 | 6.7901E-02 | -1.9433E-02 |
| 8 | -18.655 | -3.3446E-03 | -7.179E-02 | -6.6175E-03 | -8.9456E-03 | 2.2171E-02 | -2.689E-02 |
| 9 | 1.5137 | 1.0604E-01 | -7.3322E-02 | 5.5022E-02 | -8.4821E-03 | -1.0929E-02 | 8.1085E-03 |
| 10 | -14.57 | -1.1596E-01 | 1.3253E-02 | 5.6823E-03 | -8.3948E-04 | -1.1601E-04 | 1.9781E-05 |
| 11 | -5.2982 | -7.2092E-02 | 2.1715E-02 | -5.7575E-03 | 9.3318E-04 | -8.6905E-05 | 3.9676E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.898 | mm | 0.0156 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
