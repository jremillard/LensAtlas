# Miniature camera lens, 5 elements, 3.898 mm

- lens: US9746642B2/embodiment-3
- source: US9746642B2
- example: Embodiment 3, in text.md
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
| 2 | 1.7323 | 0.6539 | 1.5441 / 56 | element 1, asphere |
| 3 | -5.4809 | 0.0861 | air | asphere |
| 4 | infinity | 0.24 | 1.6504 / 21.5 | element 2 |
| 5 | 2.7506 | 0.2968 | air | asphere |
| 6 | -8.0944 | 0.398 | 1.5441 / 56 | element 3, asphere |
| 7 | -3.0946 | 0.1901 | air | asphere |
| 8 | -1.8626 | 0.36 | 1.6504 / 21.5 | element 4, asphere |
| 9 | -2.0644 | 0.6111 | air | asphere |
| 10 | 2.1049 | 0.6953 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.2477 | 0.2738 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64 |  |
| 13 | infinity | 0.6741 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.25816 | -1.0152E-02 | 1.7388E-02 | -1.0433E-01 | 1.2506E-01 | -1.0026E-01 | 1.8468E-02 |
| 3 | -71.599 | -1.1827E-03 | -5.4963E-02 | -3.3789E-02 | 9.9281E-02 | -1.2487E-01 | 4.7504E-02 |
| 5 | -24.59 | 3.6366E-02 | -4.1954E-02 | 3.5901E-02 | 2.36E-02 | -6.0953E-02 | -8.2438E-03 |
| 6 | 76.768 | -1.0482E-01 | -1.8911E-02 | 1.55E-01 | -5.8127E-02 | 5.1986E-02 | -3.6852E-02 |
| 7 | -60.861 | -8.6787E-02 | 5.6176E-03 | 5.5537E-02 | -6.8064E-02 | 5.1767E-02 | -5.7525E-03 |
| 8 | -18.129 | 2.8585E-02 | -7.6967E-02 | -4.1065E-04 | -7.8488E-03 | 1.5181E-02 | -2.5219E-02 |
| 9 | 1.2695 | 1.3159E-01 | -7.6516E-02 | 5.114E-02 | -1.0528E-02 | -9.851E-03 | 6.9349E-03 |
| 10 | -14.928 | -1.0899E-01 | 1.0952E-02 | 5.6367E-03 | -7.9019E-04 | -1.0884E-04 | 1.8139E-05 |
| 11 | -5.2291 | -7.2029E-02 | 2.177E-02 | -5.822E-03 | 9.3019E-04 | -8.1486E-05 | 3.3726E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.898 | mm | 0.0156 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
