# Miniature camera lens, 4 elements, 2.918 mm, f/2.8

- lens: US7841785B2/example-2
- source: US7841785B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.918
- f_number: 2.8
- half_field_deg: 30.96
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
portable terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric
surfaces. The focal length is 2.918 mm at f/2.8, with a half field of 30.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.893 | 0.361 | 1.5305 / 55.72 | element 1, asphere |
| 2 | infinity | 0.302 | 1.4997 / 62.16 | stop |
| 3 | infinity | 0.159 | 1.5834 / 30.23 | element 2 |
| 4 | 1.459 | 0.508 | air | asphere |
| 5 | 9.342 | 0.187 | 1.5305 / 55.72 | element 3, asphere |
| 6 | infinity | 0.411 | 1.4997 / 62.16 |  |
| 7 | infinity | 0.441 | 1.5305 / 55.72 | element 4 |
| 8 | 17.669 | 0.809 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0109 | -5E-03 | 9.04E-02 | -1.75E-01 | -3.06E-01 | -1.32E-01 | 5.97E+00 | -7.17E+00 |
| 4 | 4.09 | 1.01E-01 | 2.25E-01 | 1.25E-03 | 3.27E+00 | -3.52E+00 | 2.75E-01 | -8.8E-01 |
| 5 | -370 | -1.6E-01 | -1.94E-02 | -2.97E-02 | -6.92E-02 | -9.81E-02 | 3.33E-02 | 3.63E-01 |
| 8 | 99.3 | -5.49E-02 | -4.07E-02 | -8.86E-03 | 1.03E-03 | 1.44E-03 | -9.4E-05 | -1.15E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5E+00 | -6.89E-03 |
| 4 | -4.84E+01 | -2.7E+01 |
| 5 | 0 | 0 |
| 8 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.918 | mm | 0.0117 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
