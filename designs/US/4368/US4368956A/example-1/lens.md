# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4368956A/example-1
- source: US4368956A
- example: EXAMPLE 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.85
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
- Half field: 29.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.515 | 7.431 | 1.7725 / 49.6 | element 1 |
| 2 | 138.466 | 3.069 | air |  |
| 3 | -170.178 | 2.654 | 1.80518 / 25.4 | element 2 |
| 4 | 54.998 | 10.753 | air |  |
| 5 | 72.652 | 6.633 | 1.58144 / 40.7 | element 3 |
| 6 | -76.656 | 20.323 | air |  |
| 7 | -21.267 | 2.654 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -38.427 | 44.592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 8.584793E-07 | -5.929712E-09 | 3.097644E-11 | 1.536608E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 44.592 | mm | 0.6 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is the one of the reference sphere (r7*). The terms a1 to a5 are those of
  the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9. The aspheric departures that the
  patent prints at 0.7 and 0.5 of the radius follow to all digits.
- The text prints no radius for surface 8. It is calculated from the focal length, -38.427, and the
  printed back focal length (44.592) then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
