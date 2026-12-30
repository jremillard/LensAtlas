# Miniature camera lens, 4 elements, 3.64 mm

- lens: US9158095B2/example-4
- source: US9158095B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: not given
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Optical unit and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 3.64 mm, with a half field of 31.4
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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.266 | 0.734 | 1.51 / 57.3 | element 1, asphere |
| 2 | infinity | 0.5 | 1.52 / 64.2 |  |
| 3 | infinity | 0.05 | 1.51 / 57 | element 2 |
| 4 | 3.142 | 0.609 | air | asphere |
| 5 | 60.544 | 0.835 | 1.59 / 30 | element 3, asphere |
| 6 | -2.867 | 0.373 | air | asphere |
| 7 | -1.13 | 0.6 | 1.59 / 30 | element 4, asphere |
| 8 | -11.518 | 0.3 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.00221 | -1.13E-02 | 8.04E-03 | -1.88E-02 | 1.14E-02 |
| 4 | 3.358 | 8.11E-02 | -2.48E-02 | 2.39E-01 | -1.1E-01 |
| 5 | -10 | -2.71E-02 | -7.24E-02 | 4.35E-02 | -6.62E-02 |
| 6 | 2.165 | 5.97E-02 | 1.32E-02 | -2.3E-02 | 4.8E-03 |
| 7 | -0.856 | 7.32E-02 | 9.25E-03 | -5.87E-03 | 8.49E-04 |
| 8 | 10 | -2.46E-02 | -2.48E-03 | -1.39E-03 | 3.19E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
