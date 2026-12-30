# Miniature camera lens, 3 elements, 2.63 mm, f/2.7

- lens: US8797658B2/embodiment-2
- source: US8797658B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.7
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 2.63 mm at f/2.7, with a half field of 33.1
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop |
| 2 | 1.026 | 0.41 | 1.544 / 55.9 | element 1, asphere |
| 3 | 22.222 | 0.261 | air | asphere |
| 4 | -1.059 | 0.476 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.005 | 0.471 | air | asphere |
| 6 | 0.883 | 0.384 | 1.53 / 55.8 | element 3, asphere |
| 7 | 0.84 | 0.5 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3953 | 1.2366E-01 | -1.2861E-01 | -6.9311E-02 | 2.4676E-01 | -1.4445E+01 | 0 |
| 3 | -1 | -2.718E-01 | -6.751E-01 | -5.8245E-01 | -5.2149E+00 | -5.355E-01 | 0 |
| 4 | 0.04745 | -3.8049E-01 | 9.8171E-01 | -1.2047E+00 | -1.1811E+01 | 4.0529E+00 | 4.5102E+01 |
| 5 | 3.7401 | -2.2431E-01 | 1.144E+00 | -9.3353E-02 | -1.1598E+00 | 2.2264E+00 | -6.5253E-01 |
| 6 | -3.0589 | -4.293E-01 | 2.7631E-01 | -8.6468E-02 | -9.2893E-03 | 9.9517E-03 | -3.1275E-04 |
| 7 | -2.9754 | -3.3797E-01 | 2.0726E-01 | -8.9116E-02 | 1.4944E-02 | 1.4141E-04 | -3.8743E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
