# Miniature camera lens, 6 elements

- lens: US9547151B2/embodiment-4
- source: US9547151B2
- example: Embodiment 4, in text.md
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

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 6.861 mm.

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
| 1 | 2.784 | 1.209 | 1.531 / 55.75 | element 1, asphere |
| 2 | 44.569 | 0.165 | air | asphere |
| 3 | 6.848 | 0.4 | 1.651 / 21.54 | element 2, asphere |
| 4 | 3.391 | 1.176 | air | asphere |
| 5 | 18.892 | 0.591 | 1.636 / 23.91 | element 3, asphere |
| 6 | 11.886 | 0.416 | air | asphere |
| 7 | -200.467 | 1.717 | 1.531 / 55.75 | element 4, asphere |
| 8 | -2.116 | 0.229 | air | asphere |
| 9 | -25.448 | 0.5 | 1.531 / 55.75 | element 5, asphere |
| 10 | -300 | 0.249 | air | asphere |
| 11 | -9.003 | 0.5 | 1.544 / 56.11 | element 6, asphere |
| 12 | 2.772 | 0.6 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0307 | 7.17E-04 | 3.8E-04 | -1.17E-04 | 5.03E-05 | -4.33E-06 | 6.06E-07 |
| 2 | 10 | -1.27E-02 | 9.05E-03 | -2.51E-03 | 2.59E-04 | 2.17E-05 | -5.12E-06 |
| 3 | 0.974 | -3.84E-02 | 1.86E-02 | -4.83E-03 | 5.12E-04 | -1.7E-06 | -1.59E-06 |
| 4 | 0.378 | -2.92E-02 | 1.44E-02 | -3.34E-03 | 4.05E-04 | -1.44E-06 | 6.94E-06 |
| 5 | -1 | -2.19E-02 | -9.58E-05 | 1.23E-04 | -1.1E-05 | 7.85E-06 | -1.43E-06 |
| 6 | -90 | -1.44E-02 | -6.15E-04 | 7.53E-05 | 2.04E-05 | 3.99E-06 | -5.75E-07 |
| 7 | -1 | -9.01E-03 | 1.29E-03 | -1.03E-03 | 2.37E-04 | -2.02E-05 | 5.17E-07 |
| 8 | -3.87 | -1.86E-02 | 3.85E-03 | -7.17E-04 | 6.61E-05 | -5.13E-07 | -1.61E-07 |
| 9 | 29 | -1.54E-02 | 1.25E-03 | -2.53E-05 | -2.72E-06 | 2.99E-07 | -8.92E-09 |
| 10 | -1 | -1.29E-03 | -1.44E-04 | -1.02E-06 | 7.73E-08 | 5.39E-09 | 1.93E-10 |
| 11 | -1 | 2.29E-03 | 8.65E-05 | -2.72E-06 | -6.62E-08 | 1.86E-09 | 4.95E-11 |
| 12 | -8.19 | -9.77E-03 | 1.16E-03 | -1.27E-04 | 9.4E-06 | -3.56E-07 | 5.17E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.549 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 6.861 mm follows from the table.
