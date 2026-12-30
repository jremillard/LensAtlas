# Objective for optical discs, one lens, 1.765 mm, NA 0.85, 400 nm

- lens: US6512640B2/example-7
- source: US6512640B2
- example: Example 7 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.765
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
- Entrance pupil diameter 3.0005.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53773 | 2.5 | 1.85614 / 37 | objective, asphere |
| 2 | -21.60833 | 0.38 | air | asphere |
| 3 | infinity | 0.1 | 1.62158 / 30 | cover layer of the disc |
| 4 | infinity | -0.0002859 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.329489 | -1.68113E-03 | -9.13997E-04 | -1.27668E-04 | -3.19026E-04 | 6.91773E-05 | -2.41646E-05 | -1.87683E-05 |
| 2 | 199.72542 | 3.44557E-01 | -1.19299E+00 | 1.81507E+00 | -1.10457E+00 | -2.52229E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.765 | mm | 0.00706 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is 0.015 waves (rms) at the best focus; the patent prints 0.005.
- The table was read by an AI from the text of the patent and traced before it was taken.
