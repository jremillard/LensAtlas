# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4368956A/example-4
- source: US4368956A
- example: EXAMPLE 4 in text.md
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
| 1 | 24.2 | 7.631 | 1.62299 / 58.2 | element 1 |
| 2 | 64.557 | 2.79 | air |  |
| 3 | -83.987 | 2.857 | 1.80518 / 25.4 | element 2 |
| 4 | 165.675 | 9.509 | air |  |
| 5 | 57.757 | 6.588 | 1.60342 / 38 | element 3 |
| 6 | -60.352 | 11.783 | air |  |
| 7 | -20.022 | 2.855 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -47.418 | 45.988 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -7.9227E-03 | 8.663171E-05 | -1.077759E-05 | -7.975899E-07 | 4.093707E-08 | -2.17746E-09 | -5.164162E-11 | 4.784007E-14 | 1.170928E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 4 in text.md |
| bf | paraxial focus from the last surface |  | 45.988 | mm | 0.6 | printed | EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is the one of the reference sphere (r7*). The terms a1 to a5 are those of
  the powers 2, 4, 6, 8, 10 and b1 to b4 those of 3, 5, 7, 9. The aspheric departures that the
  patent prints at 0.7 and 0.5 of the radius follow to all digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
