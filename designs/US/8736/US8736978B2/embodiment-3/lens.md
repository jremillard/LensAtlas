# Miniature camera lens, 5 elements, 3.76 mm, f/2.43

- lens: US8736978B2/embodiment-3
- source: US8736978B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.43
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.76 mm at
f/2.43, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.139 | air | stop |
| 2 | 1.72 | 0.471 | 1.544 / 55.9 | element 1, asphere |
| 3 | -74.074 | 0.136 | air | asphere |
| 4 | 5.045 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.026 | 0.318 | air | asphere |
| 6 | -41.52 | 0.329 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.749 | 0.358 | air | asphere |
| 8 | -0.761 | 0.266 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.04 | 0.12 | air | asphere |
| 10 | 1.622 | 0.927 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.545 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.514 / 56.8 |  |
| 13 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6612 | -2.3782E-02 | 4.4425E-03 | -1.4465E-01 | 6.2409E-03 | 1.8464E-01 | -2.2589E-01 | 0 |
| 3 | 20 | -1.3432E-01 | 4.7175E-02 | -3.3841E-02 | -2.6105E-02 | -4.9061E-03 | -5.3215E-02 | 3.7245E-03 |
| 4 | -90 | -1.6818E-01 | 2.6265E-01 | 8.0013E-02 | -2.1387E-01 | -9.2526E-02 | 1.5134E-01 | 4.7164E-04 |
| 5 | -4.3182 | -1.5689E-01 | 3.4864E-01 | -1.5802E-01 | 8.6585E-02 | -1.2616E-01 | 2.4479E-02 | -3.2436E-04 |
| 6 | 20 | -1.4393E-01 | -1.5927E-01 | 7.8238E-01 | -1.8006E+00 | 2.833E+00 | -1.9326E+00 | 3.7936E-01 |
| 7 | 1.7734 | -4.406E-02 | -3.7431E-02 | 7.0496E-02 | 1.0857E-01 | -3.3551E-03 | -2.8534E-02 | 0 |
| 8 | -3.9354 | -1.1184E-01 | 4.2497E-02 | 1.7356E-01 | -9.2556E-02 | -1.8278E-02 | 2.3662E-03 | 3.7245E-03 |
| 9 | -0.77155 | 1.0195E-01 | -1.967E-02 | 4.1763E-02 | 1.71E-02 | -6.5421E-03 | -6.5733E-03 | 4.7164E-04 |
| 10 | -14.727 | -2.1297E-01 | 1.572E-01 | -1.2243E-01 | 7.6052E-02 | -2.648E-02 | 4.6435E-03 | -3.2436E-04 |
| 11 | -6.9782 | -9.1627E-02 | 4.6208E-02 | -2.2337E-02 | 7.8448E-03 | -1.761E-03 | 2.2277E-04 | -1.1815E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
