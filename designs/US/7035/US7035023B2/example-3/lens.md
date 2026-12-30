# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-3
- source: US7035023B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.5 mm at f/4, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 4.378 | 1.3 | 1.63246 / 63.8 | element 1, asphere |
| 3 | -1.306 | 0.41 | air | asphere |
| 4 | -0.868 | 1 | 1.81 / 41 | element 2, asphere |
| 5 | -2.928 | 0.7 | air | asphere |
| 6 | 4.158 | 1.45 | 1.63246 / 63.8 | element 3, asphere |
| 7 | 14.493 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.594335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.9116 | -8.03371E-02 | 3.48264E-02 | -3.9764E-01 | 4.25675E-01 |
| 3 | -5.34773 | -2.66097E-01 | 2.377E-01 | -2.17984E-01 | 7.83461E-02 |
| 4 | -2.39867 | -6.65105E-02 | 1.75921E-01 | -1.9524E-01 | 9.34029E-02 |
| 5 | -19.7321 | 2.38197E-02 | 2.91782E-02 | -1.40981E-02 | 2.53952E-03 |
| 6 | -6.0553 | 3.8102E-03 | -1.09442E-04 | 5.84536E-05 | -4.99909E-06 |
| 7 | -19.9346 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
