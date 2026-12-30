# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-5
- source: US7035023B2
- example: Example 5, in text.md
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
| 2 | 4.571 | 1.3 | 1.6097 / 57.8 | element 1, asphere |
| 3 | -1.184 | 0.34 | air | asphere |
| 4 | -0.781 | 1 | 1.6932 / 33.7 | element 2, asphere |
| 5 | -5.067 | 0.7 | air | asphere |
| 6 | 2.229 | 1.45 | 1.6097 / 57.8 | element 3, asphere |
| 7 | 8.238 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.898431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 12.9338 | -8.23872E-02 | 3.36772E-02 | -3.95698E-01 | 3.80852E-01 |
| 3 | -4.5344 | -2.80582E-01 | 2.45983E-01 | -2.20601E-01 | 7.17222E-02 |
| 4 | -1.97915 | -8.0182E-02 | 1.89678E-01 | -1.90093E-01 | 8.22586E-02 |
| 5 | -3.10803 | 1.89307E-02 | 3.03647E-02 | -1.32239E-02 | 2.18279E-03 |
| 6 | -6.07102 | 4.39684E-03 | -3.21877E-04 | 5.72298E-05 | -3.06716E-06 |
| 7 | -22.5246 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
