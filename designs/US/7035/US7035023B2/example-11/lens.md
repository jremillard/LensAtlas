# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-11
- source: US7035023B2
- example: Example 11, in text.md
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
| 2 | 3.226 | 1.3 | 1.583126 / 59.4 | element 1, asphere |
| 3 | -1.101 | 0.31 | air | asphere |
| 4 | -0.792 | 1 | 1.81474 / 37 | element 2, asphere |
| 5 | -5.364 | 0.44 | air | asphere |
| 6 | 2.081 | 1.45 | 1.583126 / 59.4 | element 3, asphere |
| 7 | 11.393 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.947763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.00738 | -7.954E-02 | 2.87796E-02 | -3.09738E-01 | 2.55455E-01 |
| 3 | -4.81855 | -2.43287E-01 | 2.39557E-01 | -3.12325E-01 | 1.43942E-01 |
| 4 | -3.06122 | -6.55253E-02 | 1.4367E-01 | -2.64191E-01 | 1.62563E-01 |
| 5 | -64.069 | 2.89728E-02 | 1.74279E-02 | -1.22688E-02 | 2.80179E-03 |
| 6 | -6.04472 | 3.96381E-03 | 5.71391E-05 | 5.57264E-06 | -1.22618E-06 |
| 7 | -53.1874 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
