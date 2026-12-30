# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4413888A/example-4
- source: US4413888A
- example: EXAMPLE 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for compact cameras by Canon. The rear lens has an aspheric front surface and is meant
to be molded from plastic. It has four elements. The focal length is 100 mm at f/2.8, with a half
field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.38 | 8.2 | 1.7725 / 49.6 | element 1 |
| 2 | 110.67 | 3.49 | air |  |
| 3 | -184.09 | 2.65 | 1.76182 / 26.6 | element 2 |
| 4 | 50.22 | 8.01 | air |  |
| 5 | 115.31 | 5.56 | 1.8061 / 40.9 | element 3 |
| 6 | -107.02 | 25.97 | air |  |
| 7 | -20.09 | 3.17 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -24.71 | 48.58043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 4.422E-04 | -5.585E-05 | 5.967E-06 | -4.613E-07 | 1.353E-08 | 3.007E-09 | -1.928E-10 | -5.191E-12 | 4.639E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  7: A10). The field is clearly sharper with it.
- The glasses stand in the first four lines of the table; glass i belongs to lens i.
- The radius of surface 7 is the one of the reference sphere (R7*). The terms a1 to a5 are those of
  the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9. The printed focal length follows only
  with the term a1.
- The table was read by an AI from the text of the patent and traced before it was taken.
