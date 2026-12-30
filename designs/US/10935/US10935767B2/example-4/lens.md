# Wide-angle lens, 6 elements, 2.29 mm, f/2.5

- lens: US10935767B2/example-4
- source: US10935767B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.29
- f_number: 2.5
- half_field_deg: 65
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 6 elements and 11
aspheric surfaces. The focal length is 2.29 mm at f/2.5, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4115 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 0.297 | 1.5371 / 59.7 | element 1 |
| 2 | 1.427 | 0.823 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.525 | 0.284 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -14.727 | 0.028 | air | asphere |
| 6 | 1.989 | 0.719 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.765 | 0.03 | air | asphere |
| 8 | -4.416 | 0.234 | 1.6689 / 21.9 | element 4, asphere |
| 9 | 10.068 | 0.475 | air | asphere |
| 10 | 2.576 | 0.733 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 3.283 | 0.473 | air | asphere |
| 12 | -6.086 | 0.246 | 1.6689 / 21.9 | element 6, asphere |
| 13 | 4.142 | 0.16 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64 |  |
| 15 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 8.079E-02 | 8.943E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 5.733E-02 | -3.539E-01 | 5.452E-01 | -1.102E+00 | 0 | 0 | 0 |
| 5 | 0 | -2.481E-03 | -6.686E-01 | 1.394E+00 | -1.425E+00 | 0 | 0 | 0 |
| 6 | 0 | -9.953E-02 | -3.865E-01 | 5.781E-01 | -2.218E-01 | 0 | 0 | 0 |
| 7 | 0 | -2.564E-01 | 1.857E-01 | -5.165E-02 | -1.136E-03 | 0 | 0 | 0 |
| 8 | 0 | 1.748E-02 | 1.25E-01 | -9.787E-02 | -3.044E-02 | 0 | 0 | 0 |
| 9 | 0 | 2.157E-01 | 1.537E-01 | -1.432E-01 | -7.412E-02 | -1.109E-01 | 3.267E-01 | -1.616E-01 |
| 10 | 0 | -2.133E-01 | 2.118E-01 | -2.878E-01 | 3.013E-01 | -1.85E-01 | 5.764E-02 | -6.998E-03 |
| 11 | 0 | -8.199E-02 | -1.587E-02 | 1.172E-02 | -9.381E-03 | 1.016E-03 | 7.069E-04 | -2.936E-04 |
| 12 | 0 | -4.251E-02 | -1.777E-02 | 8.796E-04 | 6.072E-03 | -6.467E-03 | 1.065E-04 | 5.41E-04 |
| 13 | 0 | -1.106E-01 | 2.847E-02 | -9.564E-03 | 3.138E-03 | -8.436E-04 | 1.353E-04 | -8.052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.29 | mm | 0.00916 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
