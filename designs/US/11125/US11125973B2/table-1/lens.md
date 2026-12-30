# Miniature camera lens, 4 elements, 2.9 mm

- lens: US11125973B2/table-1
- source: US11125973B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system comprising four lenses of ++++ refractive powers". It has 4 elements and 8 aspheric surfaces.
The focal length is 2.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.219 | 0.72 | 1.6174 / 23.52 | element 1, asphere |
| 2 | 2 | 0.228 | air | asphere |
| 3 | 1.739 | 0.59 | 1.5354 / 56.09 | element 2, asphere |
| 4 | 2.691 | 0.394 | air | asphere |
| 5 | 84 | 0.69 | 1.5354 / 56.09 | element 3, asphere |
| 6 | -2.677 | 0.1 | air | asphere |
| 7 | 1.22 | 0.513 | 1.5354 / 56.09 | element 4, asphere |
| 8 | 1.246 | 0.665 | air | asphere |
| 9 | infinity | 0.221 | 1.5084 / 64.17 |  |
| 10 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.4962 | -2.765E-02 | 4.327E-02 | -6.624E-02 | 5.756E-02 | -2.737E-02 | 6.29E-03 | -5.9E-04 |
| 2 | -2.619 | -7.87E-02 | 2.187E-02 | 2.268E-02 | -1.586E-02 | 2.48E-03 | 1.8E-04 | -7E-05 |
| 3 | -6.344 | 1.03E-03 | -1.551E-01 | 1.348E-01 | -5.344E-02 | 1.445E-02 | -2.78E-03 | 2.5E-04 |
| 4 | -0.5508 | 2.536E-02 | -1.899E-01 | 1.069E-01 | -9.16E-03 | -1.38E-02 | 5.97E-03 | -7.8E-04 |
| 5 | 92.09 | 2.194E-01 | -2.318E-01 | 1.677E-01 | -8.951E-02 | 2.954E-02 | -4.07E-03 | -3E-05 |
| 6 | -21.43 | -1.058E-02 | -6.557E-02 | 1.884E-01 | -2.026E-01 | 1.095E-01 | -2.89E-02 | 2.94E-03 |
| 7 | -0.9737 | -4.776E-02 | -4.548E-02 | 8.93E-03 | 1.83E-03 | -4.5E-04 | -1.7E-06 | -1.7E-14 |
| 8 | -1.589 | 6.506E-02 | -1.328E-01 | 6.991E-02 | -2.038E-02 | 3.56E-03 | -3.4E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
