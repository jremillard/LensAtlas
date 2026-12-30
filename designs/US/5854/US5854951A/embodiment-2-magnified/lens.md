# Camera viewfinder, magnified mode, 0.51 times, 4 elements

- lens: US5854951A/embodiment-2-magnified
- source: US5854951A
- example: Embodiment 2, magnified mode, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera viewfinder by Olympus from the patent "Finder", second embodiment in the magnified mode:
objective with one aspheric surface, field frame, eyepiece and an added lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.7059 | 4 | 1.6968 / 55.53 | element 1 |
| 2 | -19.3597 | 2 | air | asphere |
| 3 | 14.3443 | 21.3509 | 1.51633 / 64.15 | element 2 |
| 4 | -28 | 0.1 | air |  |
| 5 | infinity | 24.9498 | air | field frame |
| 6 | 199.7877 | 5.0502 | 1.51633 / 64.15 | element 3 |
| 7 | infinity | 1.0352 | air |  |
| 8 | 24.9504 | 2 | 1.51633 / 64.15 | element 4 |
| 9 | -47.5794 | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 1 | 9.3987E-05 | -1.6295E-06 | 6.6035E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_eyepiece | focal length of the eyepiece, all lenses behind the field frame |  | 29.9 | mm | 0.13 | printed | text of the second embodiment: magnification 8.36 = 250 mm / f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.506; the light reaches the eye with -0.50
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The table is developed straight; the prism that turns the picture upright is not in it.
- The field frame at surface 5 is the picture of the objective, focal length 15.0 mm.
- Surfaces 1 to 4 are the objective of the first embodiment, as the text says.
- The text prints 29 mm for this eyepiece. Its printed magnification of 8.36 is 250 mm divided by
  29.9 mm, and the table gives 29.90 mm, so 29 is a cut-off number.
- The table was read by an AI from the text of the patent and traced before it was taken.
