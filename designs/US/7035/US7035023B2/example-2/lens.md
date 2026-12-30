# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-2
- source: US7035023B2
- example: Example 2, in text.md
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
| 2 | 4.378 | 1.3 | 1.7143 / 38.9 | element 1, asphere |
| 3 | -1.276 | 0.29 | air | asphere |
| 4 | -0.797 | 1 | 1.83917 / 23.9 | element 2, asphere |
| 5 | -3.413 | 0.7 | air | asphere |
| 6 | 3.086 | 1.45 | 1.69384 / 53.1 | element 3, asphere |
| 7 | 9.047 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.948332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.9204 | -7.99231E-02 | 3.48264E-02 | -3.9764E-01 | 4.25675E-01 |
| 3 | -5.30315 | -2.66192E-01 | 2.377E-01 | -2.17984E-01 | 7.83461E-02 |
| 4 | -2.27857 | -6.67579E-02 | 1.75921E-01 | -1.9524E-01 | 9.34029E-02 |
| 5 | -19.7347 | 2.47475E-02 | 2.91784E-02 | -1.40981E-02 | 2.53952E-03 |
| 6 | -6.04971 | 3.13146E-03 | -1.10723E-04 | 5.84522E-05 | -4.99909E-06 |
| 7 | -19.9347 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
