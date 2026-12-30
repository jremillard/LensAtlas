# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4368956A/example-3
- source: US4368956A
- example: EXAMPLE 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for compact cameras by Canon. The rear lens has an aspheric front surface and is meant
to be molded from plastic. It has four elements. The focal length is 100 mm at f/3.5.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.374 | 8.148 | 1.62299 / 58.2 | element 1 |
| 2 | 257.506 | 1.384 | air |  |
| 3 | -190.781 | 2.857 | 1.80518 / 25.4 | element 2 |
| 4 | 60.902 | 12.904 | air |  |
| 5 | 65.657 | 5.592 | 1.60342 / 38 | element 3 |
| 6 | -157.816 | 13.121 | air |  |
| 7 | -20.593 | 2.857 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -32.946 | 42.888 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -7.31674E-03 | 6.03929E-05 | -1.276859E-05 | -8.819042E-07 | 4.480833E-08 | 1.273531E-09 | -1.675822E-10 | -6.598211E-12 | 9.252578E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |
| bf | paraxial focus from the last surface |  | 42.888 | mm | 0.6 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is the one of the reference sphere (r7*). The terms a1 to a5 are those of
  the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9. The aspheric departures that the
  patent prints at 0.7 and 0.5 of the radius follow to all digits.
- The patent prints b2 = 8.819042 x 10^-7 without a minus sign. With it the two printed aspheric
  departures (1.9239 x 10^-3 and 4.4060 x 10^-4) follow to all digits, without it not.
- The table was read by an AI from the text of the patent and traced before it was taken.
