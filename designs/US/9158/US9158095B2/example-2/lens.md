# Miniature camera lens, 5 elements, 3.67 mm

- lens: US9158095B2/example-2
- source: US9158095B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: not given
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Optical unit and imaging apparatus". It
has 5 elements and 5 aspheric surfaces. The focal length is 3.67 mm, with a half field of 31.6
degrees.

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
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.374 | 0.6 | 1.51 / 53.1 | element 1 |
| 2 | infinity | 0.5 | 1.52 / 64.2 |  |
| 3 | infinity | 0.11 | 1.6 / 30 | element 2 |
| 4 | 3.902 | 0.649 | air | asphere |
| 5 | 14.528 | 0.156 | 1.6 / 30 | element 3, asphere |
| 6 | infinity | 0.418 | 1.52 / 64.2 |  |
| 7 | infinity | 0.5 | 1.6 / 30 | element 4 |
| 8 | -2.868 | 0.435 | air | asphere |
| 9 | -1.251 | 0.7 | 1.59 / 30 | element 5, asphere |
| 10 | -15.033 | 0.25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 10 | 2.89E-02 | 7.62E-02 | -1.43E-01 | 1.74E-01 |
| 5 | 10 | -2.48E-02 | -2.6E-02 | 1.21E-02 | -1.84E-02 |
| 8 | -4.839 | 1.56E-02 | -5.13E-02 | 2.77E-02 | -5.36E-03 |
| 9 | -3.163 | -4.57E-02 | -8.12E-02 | 6.84E-02 | -1.37E-02 |
| 10 | -10 | 4.34E-02 | -4.64E-02 | 1.23E-02 | -1.16E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
