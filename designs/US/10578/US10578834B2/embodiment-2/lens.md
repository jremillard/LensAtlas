# Miniature camera lens, 6 elements, 3.78 mm, f/2.2

- lens: US10578834B2/embodiment-2
- source: US10578834B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.78 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.623 | 0.235 | 1.5352 / 56.09 | element 1, asphere |
| 2 | 1.574 | 0.083 | air | asphere |
| 3 | 1.054 | 0.3 | 1.5935 / 67 | element 2, asphere |
| 4 | 1.822 | 0.295 | air | asphere |
| 5 | 2.71 | 0.23 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 1.811 | 0.233 | air | asphere |
| 7 | 6.266 | 0.766 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -2.172 | 0.663 | air | asphere |
| 9 | -2.49 | 0.4 | 1.6613 / 20.37 | element 5, asphere |
| 10 | -4.15 | 0.259 | air | asphere |
| 11 | 1.282 | 0.491 | 1.729 / 54.04 | element 6, asphere |
| 12 | 1.009 | 0.534 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1396 | -3.8643E-02 | 9.2473E-02 | -3.0443E-04 | 8.4665E-03 | -1.2665E-01 | 2.694E-01 | -1.2367E-01 |
| 2 | -8.4569 | -2.5535E-01 | 2.6418E-01 | 2.514E-01 | -5.0643E-01 | 1.2881E-02 | 5.3953E-01 | -1.8863E-01 |
| 3 | 0.028816 | -4.4036E-01 | 1.7729E-01 | -2.1328E-01 | -1.0955E-01 | 1.2282E-01 | 1.5764E-01 | -2E-01 |
| 4 | 0.64953 | 1.1649E-02 | -2.8818E-01 | 1.4E-01 | 2.5481E-03 | -2.7329E-02 | -5.5039E-02 | 2.6442E-02 |
| 5 | -0.25525 | -2.3658E-01 | 1.6861E-01 | -1.036E-03 | -2.1524E-02 | -1.8072E-02 | -1.3438E-03 | 5.3487E-03 |
| 6 | -0.15893 | -2.7191E-01 | 1.9842E-01 | -4.732E-02 | -1.3024E-03 | -8.3718E-03 | -5.5014E-05 | 4.0343E-03 |
| 7 | -10.698 | -1.7432E-02 | -1.0158E-02 | 3.4225E-02 | -9.2429E-03 | -5.5871E-03 | 3.6111E-04 | 5.9063E-04 |
| 8 | -1.0743 | -5.454E-03 | -8.7917E-03 | 1.1458E-02 | 2.1101E-03 | -2.5154E-04 | -1.8179E-04 | -3.6164E-04 |
| 9 | -31.726 | -3.1697E-02 | 6.9455E-03 | 2.4176E-04 | 7.9849E-04 | 1.0883E-04 | -1.3041E-04 | 1.4445E-05 |
| 10 | 1.6306 | 2.7572E-02 | -1.1814E-02 | 3.8189E-03 | -1.982E-04 | 6.738E-05 | 5.1682E-05 | -1.6099E-05 |
| 11 | -5.5538 | -9.2366E-02 | 1.5431E-02 | -3.1834E-03 | 1.4616E-04 | 7.8233E-05 | 1.3847E-05 | -3.6083E-06 |
| 12 | -4.111 | -6.1574E-02 | 1.2211E-02 | -1.9853E-03 | 1.3066E-04 | 4.6498E-06 | -7.748E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
