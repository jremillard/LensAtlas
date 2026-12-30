# Miniature camera lens, 3 elements, 4.88 mm, f/3

- lens: US7957075B2/embodiment-1
- source: US7957075B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 3
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 3 elements and 6 aspheric surfaces. The focal length is 4.88 mm at f/3, with a
half field of 29 degrees.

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
- Half field: 29.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.224 | air | stop |
| 2 | 1.60677 | 0.546 | 1.543 / 56.5 | element 1, asphere |
| 3 | 4.7257 | 1.254 | air | asphere |
| 4 | -0.67121 | 0.392 | 1.632 / 23.4 | element 2, asphere |
| 5 | -0.99378 | 0.07 | air | asphere |
| 6 | 3.6589 | 1.7 | 1.53 / 55.8 | element 3, asphere |
| 7 | -50 | 1 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 0.827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.480209 | 2.42094E-02 | 5.54097E-03 | 6.68612E-03 | 0 | 0 | 0 |
| 3 | 0 | 1.05299E-02 | -2.38629E-03 | 0 | 0 | 0 | 0 |
| 4 | -1.82721 | -2.26338E-01 | 4.0088E-01 | -4.45249E-01 | 3.52195E-01 | -1.55149E-01 | 0 |
| 5 | -1.39957 | 5.79501E-03 | 8.30761E-02 | -1.80444E-02 | 1.86474E-03 | 0 | 0 |
| 6 | -23.5772 | -7.8894E-03 | 1.5328E-03 | -1.19956E-03 | 3.80059E-04 | -3.9234E-05 | 0 |
| 7 | 0 | -2.54999E-02 | 5.21931E-03 | -1.31101E-03 | 1.11021E-04 | 3.62034E-06 | -1.01772E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
