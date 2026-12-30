# Miniature camera lens, 6 elements, 5.2 mm

- lens: US10908389B2/example-2
- source: US10908389B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Telescopic optical
imaging system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.411 | 0.755 | 1.544 / 56 | element 1, asphere |
| 2 | 9.632 | 0.05 | air | asphere |
| 3 | 8.218 | 0.23 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.549 | 0.327 | air | asphere |
| 5 | 4.18 | 0.23 | 1.544 / 56 | element 3, asphere |
| 6 | 3.068 | 0.588 | air | asphere |
| 7 | 13.7 | 0.35 | 1.65 / 21.5 | element 4, asphere |
| 8 | -16.606 | 0.747 | air | asphere |
| 9 | -5.039 | 0.35 | 1.65 / 21.5 | element 5, asphere |
| 10 | -19.171 | 0.1 | air | asphere |
| 11 | 7.63 | 0.42 | 1.516 / 55.65 | element 6, asphere |
| 12 | 3.186 | 0.04 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.181 | 9E-03 | 2E-03 | -3E-03 | 3.2E-02 | 6.5E-02 | 5.5E-02 | -2E-02 |
| 2 | 0.501 | -2.25E-01 | 9.19E-01 | -1.919E+00 | 2.344E+00 | -1.753E+00 | 7.49E-01 | -1.44E-01 |
| 3 | 22.622 | -3.19E-01 | 1.386E+00 | -2.922E+00 | 3.785E+00 | -2.975E+00 | 1.321E+00 | -2.55E-01 |
| 4 | 5.366 | -2.15E-01 | 8.64E-01 | -1.81E+00 | 2.868E+00 | -2.943E+00 | 2.011E+00 | -6.15E-01 |
| 5 | -0.949 | -3.06E-01 | 4.52E-01 | -2.25E-01 | 1.5E-02 | 2.46E-01 | -2.33E-01 | 5.4E-02 |
| 6 | -0.949 | -3.06E-01 | 4.52E-01 | -2.25E-01 | 1.5E-02 | 2.46E-01 | -2.33E-01 | 5.4E-02 |
| 7 | 95.868 | -8.5E-02 | -7.1E-02 | 1.54E-01 | -1.3E-01 | 6.6E-02 | -1.5E-02 | 0 |
| 8 | -23.337 | -4.2E-02 | -1.03E-01 | 1.72E-01 | -1.49E-01 | 8.1E-02 | -2.4E-02 | 3E-03 |
| 9 | -7.429 | 6.7E-02 | -2.63E-01 | 2.74E-01 | -1.9E-01 | 7.6E-02 | -1.4E-02 | 1E-03 |
| 10 | 61.416 | -5.6E-02 | -5.8E-02 | 8.7E-02 | -5.8E-02 | 1.9E-02 | -3E-03 | 0 |
| 11 | 8.234 | -4.46E-01 | 3.73E-01 | -1.66E-01 | 4.3E-02 | -6E-03 | 0 | 0 |
| 12 | 0.596 | -3.29E-01 | 2.68E-01 | -1.57E-01 | 6E-02 | -1.6E-02 | 2E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 12 were missing or had been read wrongly.
- Unclear: the patent prints the aspheric values of surface S5 a second time for S6. They are kept
  as printed.
