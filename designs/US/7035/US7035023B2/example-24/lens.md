# Miniature camera lens, 3 elements, 4.3 mm, f/4

- lens: US7035023B2/example-24
- source: US7035023B2
- example: Example 24, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 4
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.3 mm at f/4, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 6.761 | 1.3 | 1.80572 / 40.9 | element 1, asphere |
| 3 | -1.475 | 0.35 | air | asphere |
| 4 | -0.764 | 0.9 | 1.8331 / 24.1 | element 2, asphere |
| 5 | -2.312 | 0.66 | air | asphere |
| 6 | 3.398 | 1.3 | 1.5094 / 56 | element 3, asphere |
| 7 | 67.661 | 0.93 | air |  |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.62066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -19.7956 | -3.0482E-02 | -2.28705E-01 | 6.59758E-01 | -8.89772E-01 |
| 3 | -6.89457 | -2.53633E-01 | 2.04009E-01 | -1.29954E-01 | -1.30197E-03 |
| 4 | -1.88295 | 2.76209E-02 | 6.52651E-02 | -1.55538E-02 | -8.21704E-02 |
| 5 | -4.56242 | 6.65126E-02 | 7.16885E-03 | -7.93434E-04 | -3.1441E-03 |
| 6 | -4.95466 | 9.66847E-04 | -9.06469E-04 | 3.63791E-04 | -4.72104E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Example 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
