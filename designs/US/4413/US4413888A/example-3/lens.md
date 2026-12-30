# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4413888A/example-3
- source: US4413888A
- example: EXAMPLE 3 in text.md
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
to be molded from plastic. It has four elements. The focal length is 100 mm at f/2.8.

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
| 1 | 33.87 | 8.21 | 1.7725 / 49.6 | element 1 |
| 2 | 124.31 | 2.19 | air |  |
| 3 | -198.26 | 2.65 | 1.78472 / 25.7 | element 2 |
| 4 | 69.36 | 11.23 | air |  |
| 5 | 132.77 | 3.31 | 1.72 / 50.2 | element 3 |
| 6 | -108.05 | 23.7 | air |  |
| 7 | -19.48 | 3.18 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -28.3 | 43.77871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -5.14E-04 | -1.979E-05 | 1.838E-06 | -3.441E-07 | 2.06E-08 | 3.124E-09 | -1.99E-10 | -5.586E-12 | 5.105E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glasses stand in the first four lines of the table; glass i belongs to lens i.
- The radius of surface 7 is the one of the reference sphere (R7*). The terms a1 to a5 are those of
  the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9. The printed focal length follows only
  with the term a1.
- The table was read by an AI from the text of the patent and traced before it was taken.
