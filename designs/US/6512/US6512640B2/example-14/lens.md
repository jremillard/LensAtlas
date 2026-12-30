# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 405 nm

- lens: US6512640B2/example-14
- source: US6512640B2
- example: Example 14 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective by Konica for optical discs with a very large aperture and a thin cover layer (0.1 mm),
made of one lens with two aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.0005.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.64228 | 3.919 | 2.3486 / 16.6 | objective, asphere |
| 2 | -3.55612 | 0.2 | air | asphere |
| 3 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 4 | infinity | 2.43e-05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.467576 | 5.55792E-04 | -1.49475E-03 | 1.78501E-03 | -1.57718E-03 | 6.51169E-04 | -1.2725E-04 | 4.84981E-06 |
| 2 | -321.19491 | -1.9572E-01 | 3.10925E-01 | -2.44958E-01 | 4.86778E-02 | -2.5222E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.006 waves (rms) at the best focus; the patent prints 0.006.
- The table was read by an AI from the text of the patent and traced before it was taken.
