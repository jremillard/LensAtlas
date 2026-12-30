# Miniature camera lens, 6 elements

- lens: US9146385B2/embodiment-3
- source: US9146385B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 4.377 mm.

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
| 1 | 1.945 | 0.712 | 1.546 / 56.1 | element 1, asphere |
| 2 | -11.133 | 0.108 | air | asphere |
| 3 | 5.393 | 0.313 | 1.639 / 23.4 | element 2, asphere |
| 4 | 1.796 | 0.355 | air | asphere |
| 5 | -192.752 | 0.395 | 1.5465 / 56.1 | element 3, asphere |
| 6 | -5.285 | 0.115 | air | asphere |
| 7 | -5.196 | 0.315 | 1.5465 / 56.1 | element 4, asphere |
| 8 | -15.612 | 0.323 | air | asphere |
| 9 | -2.895 | 0.866 | 1.5465 / 56.1 | element 5, asphere |
| 10 | -0.92 | 0.1 | air | asphere |
| 11 | 8.644 | 0.575 | 1.5465 / 56.1 | element 6, asphere |
| 12 | 1.007 | 0.355 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.1 |  |
| 14 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1E-03 | -1.5E-02 | 1.9E-02 | -1.7E-02 | 0 |
| 2 | 0 | -4.9E-02 | 1.36E-01 | -1.6E-01 | 5.2E-02 | 0 |
| 3 | 0 | -1.76E-01 | 3.51E-01 | -3.58E-01 | 1.47E-01 | -9E-03 |
| 4 | 0 | -1.9E-01 | 2.94E-01 | -2.41E-01 | 8.7E-02 | 0 |
| 5 | 0 | -9.7E-02 | 4.5E-02 | -4E-03 | -1.3E-02 | 0 |
| 6 | 0 | -3.3E-02 | 4.1E-02 | -2.1E-02 | 1E-03 | 0 |
| 7 | 0 | -1.8E-02 | -1E-03 | 2E-03 | 1E-03 | 0 |
| 8 | 0 | -2.5E-02 | 3E-03 | -1E-03 | 0 | 0 |
| 9 | -7.32 | -4.7E-02 | 5E-02 | -3.3E-02 | 1.2E-02 | -2E-03 |
| 10 | -3.645 | -9.6E-02 | 6.3E-02 | -3.3E-02 | 1.1E-02 | -1E-03 |
| 11 | 0 | -4.1E-02 | -3E-03 | 4E-03 | -1E-03 | 0 |
| 12 | -6.137 | -4.3E-02 | 9E-03 | -2E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.85 | mm | 0.088 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.377 mm follows from the table.
