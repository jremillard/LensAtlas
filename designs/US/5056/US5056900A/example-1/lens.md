# Zoom lens, 13 elements, 1 mm, f/2

- lens: US5056900A/example-1
- source: US5056900A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 mm at f/2, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.608 | 0.159 | 1.80518 / 25.4 | element 1 |
| 2 | 3.803 | 0.736 | 1.51633 / 64.1 | element 2 |
| 3 | -8.834 | 0.027 | air |  |
| 4 | 2.927 | 0.43 | 1.63854 / 55.4 | element 3 |
| 5 | 9.488 | 0.17 | air |  |
| 6 | 10.307 | 0.711 | 1.6968 / 55.5 | element 4 |
| 7 | 1.175 | 0.34 | air |  |
| 8 | -1.6 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.6 | 0.333 | 1.84666 / 23.8 | element 6 |
| 10 | infinity | 2.56 | air |  |
| 11 | -3.205 | 0.111 | 1.7725 / 49.6 | element 7 |
| 12 | -63.136 | 0.52 | air |  |
| 13 | 6.73 | 0.277 | 1.67003 / 47.3 | element 8 |
| 14 | -2.996 | 0.458 | air |  |
| 15 | infinity | 0.347 | air | stop |
| 16 | 3.796 | 0.333 | 1.71999 / 50.3 | element 9 |
| 17 | -5.034 | 0.116 | air |  |
| 18 | -2.009 | 0.111 | 1.80518 / 25.4 | element 10 |
| 19 | 4359.769 | 0.138 | air |  |
| 20 | 3.804 | 0.333 | 1.63854 / 55.4 | element 11 |
| 21 | -3.804 | 0.971 | air |  |
| 22 | 2.042 | 0.111 | 1.80518 / 25.4 | element 12 |
| 23 | 1.316 | 0.083 | air |  |
| 24 | 2.444 | 0.333 | 1.62374 / 47.1 | element 13 |
| 25 | -4.739 | 0.555 | air |  |
| 26 | infinity | 0.833 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.509133 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Misprint corrected: the thickness of surface 6 is printed as 0.111 and taken as 0.711. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
