# Objective for optical discs, one lens, 2.647 mm, NA 0.85, 400 nm

- lens: US6512640B2/example-6
- source: US6512640B2
- example: Example 6 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.647
- numerical_aperture: 0.85
- wavelength_um: 0.4
- reading: AI

## Description

An objective by Konica for optical discs with a very large aperture and a thin cover layer (0.1 mm),
made of one lens with two aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 400 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.4999.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97771 | 4.748 | 1.56119 / 56 | objective, asphere |
| 2 | -0.81768 | 0.3 | air | asphere |
| 3 | infinity | 0.1 | 1.62158 / 30 | cover layer of the disc |
| 4 | infinity | 0.0010072 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.576418 | 2.65281E-03 | -4.13751E-04 | 3.17393E-04 | -5.91851E-05 | -4.4206E-06 | 3.62723E-06 | -4.12233E-07 |
| 2 | -19.183803 | 3.35865E-01 | -9.22525E-01 | 1.1673E+00 | -5.91738E-01 | -2.9154E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.647 | mm | 0.0106 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.023 waves (rms) at the best focus; the patent prints 0.022.
- The table was read by an AI from the text of the patent and traced before it was taken.
