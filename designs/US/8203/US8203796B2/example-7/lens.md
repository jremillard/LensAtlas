# Miniature camera lens, 5 elements, 5.43 mm, f/2.8

- lens: US8203796B2/example-7
- source: US8203796B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.43
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.43 mm at f/2.8.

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
| 1 | infinity | -0.1 | air |  |
| 2 | 2.1 | 0.85 | 1.53071 / 55.71 | element 1, asphere |
| 3 | -10 | 0.05 | air | asphere |
| 4 | 9.391 | 0.4 | 1.63494 / 23.91 | element 2, asphere |
| 5 | 2.428 | 0.76 | air | asphere |
| 6 | -3.409 | 0.66 | 1.53071 / 55.71 | element 3, asphere |
| 7 | -1.539 | 0.38 | air | asphere |
| 8 | -1.402 | 0.83 | 1.53071 / 55.71 | element 4, asphere |
| 9 | -1.3 | 0.66 | air | asphere |
| 10 | -1.908 | 0.5 | 1.53071 / 55.71 | element 5, asphere |
| 11 | 47.477 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.154 | 1.46019E-02 | 8.67027E-04 | -1E-03 | 1.78791E-05 |
| 3 | -5 | 7.8382E-03 | 2.24308E-04 | -1.09538E-04 | 1.78791E-05 |
| 4 | 3.593 | -1.9396E-02 | 1.2512E-02 | 5.66178E-04 | 1.78791E-05 |
| 5 | 1.505 | -3.04522E-02 | 1.15182E-02 | 1.85302E-04 | 1.78791E-05 |
| 6 | 1.351 | -1E-02 | 1.3E-03 | -4.49331E-04 | 1.78791E-05 |
| 7 | -1.575 | 2.33107E-02 | -5.69157E-03 | -4.49331E-04 | 1.78791E-05 |
| 8 | -0.869 | 5.99547E-02 | -6.95207E-03 | -4.49331E-04 | 1.78791E-05 |
| 9 | -1.259 | 1E-02 | 1E-03 | 0 | 1.78791E-05 |
| 10 | -0.818 | 4.38227E-02 | -4.00871E-03 | -2.87456E-05 | 1.78791E-05 |
| 11 | 15 | -8.66144E-03 | 1.01133E-03 | -1.84966E-04 | 5.56796E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.43 | mm | 0.0217 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
