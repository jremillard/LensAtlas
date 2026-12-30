# Miniature camera lens, 6 elements, 2.999 mm, f/2.9

- lens: US8064147B2/example-3
- source: US8064147B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.999
- f_number: 2.9
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
portable terminal, and method for manufacturing imaging lens". It has 6 elements and 6 aspheric
surfaces. The focal length is 2.999 mm at f/2.9, with a half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.517 | 0.165 | 1.515 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.516 / 64.1 | stop |
| 3 | infinity | 0.089 | 1.515 / 58.1 | element 2 |
| 4 | -7.691 | 0.411 | air | asphere |
| 5 | -1.239 | 0.05 | 1.541 / 33.1 | element 3, asphere |
| 6 | infinity | 0.3 | 1.516 / 64.1 |  |
| 7 | infinity | 0.2 | 1.515 / 58.1 | element 4 |
| 8 | -1.405 | 0.375 | air | asphere |
| 9 | 2.059 | 0.131 | 1.515 / 58.1 | element 5, asphere |
| 10 | infinity | 0.5 | 1.516 / 64.1 |  |
| 11 | infinity | 0.05 | 1.515 / 58.1 | element 6 |
| 12 | 1.244 | 1.025 | air | asphere |
| 13 | infinity | -0.004923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.82 | -1.65E-01 | -3.5E-02 | -4E-01 | -1.09E-01 | 0 |
| 4 | 30 | -6.98E-02 | -6.73E-03 | -1.18E-02 | 2.68E-01 | 0 |
| 5 | -6.19 | -3.26E-01 | 6.84E-01 | 4.06E-01 | -1.08E+00 | 6.22E-01 |
| 8 | 0.299 | -5.61E-02 | 4.73E-01 | 6.18E-04 | 2.22E-02 | 8.31E-02 |
| 9 | -19.6 | -2.69E-01 | 1.31E-01 | -1.04E-02 | -6.08E-02 | 3.7E-02 |
| 12 | -6.46 | -1.5E-01 | 7.59E-02 | -4.43E-02 | 1.3E-02 | -1.57E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.999 | mm | 0.012 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
