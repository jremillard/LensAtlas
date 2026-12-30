# Zoom lens, 12 elements, 33.13 mm, f/3.6

- lens: US5289317A/example-3
- source: US5289317A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.13
- f_number: 3.6
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements and
one aspheric surface. The focal length is 33.13 mm at f/3.6, with a half field of 30.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.2 | 1.3 | 1.816 / 46.6 | element 1 |
| 2 | 32.04 | 3.7 | air |  |
| 3 | -183.91 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 32.19 | 0.15 | air |  |
| 5 | 19.7 | 3.6 | 1.58347 / 30.2 | element 3, asphere |
| 6 | 205.2 | 22.69 | air |  |
| 7 | 289.44 | 2.85 | 1.497 / 81.6 | element 4 |
| 8 | -31.11 | 0.16 | air |  |
| 9 | 27.68 | 3.06 | 1.48749 / 70.2 | element 5 |
| 10 | -122.87 | 1.02 | 1.84666 / 23.9 | element 6 |
| 11 | 153.05 | 0.15 | air |  |
| 12 | 13.13 | 2.7 | 1.60311 / 60.7 | element 7 |
| 13 | 26.31 | 3 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | -167.1 | 2.04 | 1.834 / 37.2 | element 8 |
| 16 | 14.07 | 1.22 | air |  |
| 17 | 26.97 | 2.6 | 1.62606 / 39.2 | element 9 |
| 18 | -33.53 | 8.82 | air |  |
| 19 | -28.69 | 2.7 | 1.5927 / 35.3 | element 10 |
| 20 | -16.21 | 3.7 | air |  |
| 21 | -15.48 | 1.2 | 1.6968 / 55.5 | element 11 |
| 22 | -26.35 | 1.34 | air |  |
| 23 | -16.62 | 1.2 | 1.6968 / 55.5 | element 12 |
| 24 | -39.59 | 9.538093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.96935E-05 | -4.2762E-08 | -2.11643E-11 | -1.02294E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.13 | mm | 0.133 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 18 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Misprint corrected: the radius of surface 6 is printed as 105.2 and taken as 205.2. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
