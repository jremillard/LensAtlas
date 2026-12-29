# Zoom lens, 10 elements, 39.14 mm, f/3.89

- lens: US5815320A/example-5
- source: US5815320A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.14
- f_number: 3.89
- half_field_deg: 28.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 39.14 mm at f/3.89, with a half field of 28.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.99 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -186.038 | 0.15 | air |  |
| 3 | 24.637 | 2.87 | 1.48749 / 70.2 | element 2 |
| 4 | -136.398 | 0.8 | air |  |
| 5 | 144.234 | 1 | 1.51633 / 64.2 | element 3 |
| 6 | 50.23 | 2.58 | air |  |
| 7 | infinity | 3.34 | air | stop |
| 8 | -15.678 | 0.8 | 1.48749 / 70.2 | element 4 |
| 9 | 53.939 | 1.64 | air |  |
| 10 | 21.151 | 1.88 | 1.80518 / 25.4 | element 5 |
| 11 | 433.396 | 2.02 | air |  |
| 12 | 27.232 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 10.876 | 5.22 | 1.58313 / 59.4 | element 7 |
| 14 | -22.514 | 12.96 | air | asphere |
| 15 | -27.749 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -20.157 | 0.2 | air |  |
| 17 | -29.163 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | 73733.961 | 3.48 | air |  |
| 19 | -22.636 | 1.5 | 1.6968 / 55.5 | element 10 |
| 20 | -134.051 | 8.029043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.34714E-05 | 6.61108E-08 | -7.34139E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.14 | mm | 0.157 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 7, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
