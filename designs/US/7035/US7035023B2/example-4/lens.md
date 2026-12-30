# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-4
- source: US7035023B2
- example: Example 4, in text.md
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
| 2 | 4.389 | 1.3 | 1.63246 / 63.8 | element 1, asphere |
| 3 | -1.201 | 0.31 | air | asphere |
| 4 | -0.814 | 1 | 1.7143 / 38.9 | element 2, asphere |
| 5 | -6.908 | 0.7 | air | asphere |
| 6 | 2.297 | 1.45 | 1.63246 / 63.8 | element 3, asphere |
| 7 | 9.708 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.920712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 10.3994 | -8.07407E-02 | 4.48985E-02 | -3.95718E-01 | 3.80434E-01 |
| 3 | -4.63697 | -2.75335E-01 | 2.4466E-01 | -2.13547E-01 | 6.85467E-02 |
| 4 | -2.02576 | -7.95402E-02 | 1.88531E-01 | -1.85872E-01 | 8.08186E-02 |
| 5 | 0.0441681 | 1.82612E-02 | 3.04258E-02 | -1.31251E-02 | 2.20164E-03 |
| 6 | -6.30152 | 4.0827E-03 | -2.83674E-04 | 5.69613E-05 | -3.41579E-06 |
| 7 | -30.3996 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
