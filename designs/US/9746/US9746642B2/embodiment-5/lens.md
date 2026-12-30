# Miniature camera lens, 5 elements, 3.74 mm

- lens: US9746642B2/embodiment-5
- source: US9746642B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 3.74 mm.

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
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.7319 | 0.65 | 1.5441 / 56 | element 1, asphere |
| 3 | -5.8821 | 0.0827 | air | asphere |
| 4 | infinity | 0.24 | 1.6504 / 21.5 | element 2 |
| 5 | 3.1072 | 0.2852 | air | asphere |
| 6 | -6.0222 | 0.3664 | 1.5441 / 56 | element 3, asphere |
| 7 | -2.6097 | 0.2255 | air | asphere |
| 8 | -1.5235 | 0.3683 | 1.6504 / 21.5 | element 4, asphere |
| 9 | -1.9429 | 0.4234 | air | asphere |
| 10 | 1.7695 | 0.7734 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.2021 | 0.2906 | air | asphere |
| 12 | infinity | 0.11 | 1.5168 / 64 |  |
| 13 | infinity | 0.7116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.44672 | -1.6584E-02 | 2.22E-02 | -1.5259E-01 | 1.4352E-01 | -4.4741E-02 | -6.0069E-02 |
| 3 | -41.048 | -2.2113E-02 | -7.9605E-02 | -1.3978E-02 | 5.9684E-02 | -1.0126E-01 | 4.7504E-02 |
| 5 | -24.85 | 3.7284E-02 | -2.3959E-02 | 2.3177E-02 | 2.1528E-02 | -3.1495E-02 | -8.2438E-03 |
| 6 | 42.05 | -1.119E-01 | -6.4291E-02 | 1.8556E-01 | 5.0139E-02 | 5.3203E-02 | -3.6851E-02 |
| 7 | -46.901 | -1.4999E-01 | 7.1868E-03 | 7.5621E-02 | -3.7601E-02 | 7.1974E-02 | -7.5637E-03 |
| 8 | -14.963 | 3.075E-03 | -9.958E-02 | 1.6769E-02 | 3.4815E-03 | 1.0492E-02 | -2.3377E-02 |
| 9 | 0.98654 | 1.3864E-01 | -9.7041E-02 | 5.5711E-02 | -4.2291E-03 | -9.5983E-03 | 5.1068E-03 |
| 10 | -11.865 | -1.1542E-01 | 1.4369E-02 | 5.4561E-03 | -8.879E-04 | -1.1056E-04 | 2.0545E-05 |
| 11 | -5.3232 | -6.7483E-02 | 1.9416E-02 | -5.0607E-03 | 8.7905E-04 | -9.603E-05 | 5.0612E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
