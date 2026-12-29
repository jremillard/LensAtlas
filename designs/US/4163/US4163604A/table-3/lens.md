# Projection lens of three elements for a television tube, 300 mm, F/2.1

- lens: US4163604A/table-3
- source: US4163604A
- example: Table III, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of only three elements for throwing the picture of a television tube on a screen, by U.S.
Precision Lens. Each element has one aspheric surface, and two or all three are of acrylic.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.2 | 31.9 | 1.491 / 57.2 |  |
| 2 | -173.6 | 36.6 | air | asphere |
| 3 | -70.1 | 4 | 1.562 / 35.0 | asphere |
| 4 | 247 | 53.9 | air |  |
| 5 | 126.1 | 35.3 | 1.491 / 57.2 | asphere |
| 6 | -186.4 | 264.1408 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 2.14E-07 | -1.67E-11 | 8.52E-16 | 2.01E-20 |
| 3 | -1 | 8.94E-07 | -9.43E-11 | -2.19E-15 | 9.67E-19 |
| 5 | -1 | -3.66E-07 | 3.34E-11 | -1.02E-15 | -5.49E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 7 | printed | text in front of Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims print an equivalent focal length of essentially 299 mm for the same tables.
- K is -1 for all aspheres, as the text says. D, E, F and G belong to r to the power 4, 6, 8 and 10.
- Surface 2: the table prints E = -1.67E-10, claim 6 has -0.167E-10, which is taken. Surface 3: G is
  printed as 0.967E-19. The other lenses have about 1E-18, and only 0.967E-18 lets the light at the
  edge meet the rest, so the exponent is a misprint.
- The focal length comes out 2 % longer than the printed round number. The printed powers of the
  elements agree with the table within 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
