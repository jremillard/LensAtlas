# Zoom lens, 11 elements, 1 mm

- lens: US6166864A/example-3
- source: US6166864A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 28.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 11 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field of
28.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 28.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.418 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.159 | 1.28 | 1.603112 / 60.6 | element 2 |
| 3 | -54.401 | 0.05 | air |  |
| 4 | 5.371 | 0.68 | 1.639539 / 55.4 | element 3 |
| 5 | 13.218 | 0.21 | air |  |
| 6 | 11.86 | 0.2 | 1.834 / 37.2 | element 4 |
| 7 | 1.266 | 0.58 | air |  |
| 8 | -4.968 | 0.17 | 1.804 / 46.6 | element 5 |
| 9 | 4.967 | 0.15 | air |  |
| 10 | 2.681 | 0.59 | 1.84666 / 23.8 | element 6 |
| 11 | -5.821 | 0.03 | air |  |
| 12 | -4.397 | 0.17 | 1.772499 / 49.6 | element 7 |
| 13 | 8.565 | 6 | air |  |
| 14 | infinity | 0.24 | air | stop |
| 15 | 2.197 | 0.88 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.237 | 0.07 | air | asphere |
| 17 | 3.23 | 0.2 | 1.805181 / 25.4 | element 9 |
| 18 | 1.899 | 2.78 | air |  |
| 19 | 3.521 | 0.61 | 1.51633 / 64.1 | element 10 |
| 20 | -1.986 | 0.17 | 1.805181 / 25.4 | element 11 |
| 21 | -3.697 | 0.73 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.2 |  |
| 23 | infinity | 0.905202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -2.50798 | 2.04055E-02 | -2.87508E-03 | -6.23936E-04 | 1.0818E-03 | -2.36535E-04 |
| 16 | -8.84264 | 6.94108E-03 | -3.62483E-03 | 1.84163E-03 | -1.00394E-05 | -9.76033E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 13, 18, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
