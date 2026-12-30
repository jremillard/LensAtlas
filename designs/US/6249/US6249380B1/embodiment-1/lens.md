# Telescope with image stabilizing, 8 elements, about 8.3×

- lens: US6249380B1/embodiment-1
- source: US6249380B1
- example: Embodiment 1, table 1, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by Asahi from the patent "Image-blur correcting optical system for a viewing optical
apparatus": an objective, two prisms that turn the picture upright (drawn unfolded as glass blocks)
and an eyepiece. One lens of the objective part moves sideways to steady the picture. The
magnification is about 8.3×. It has 8 lens elements and 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use an entrance pupil of
  30 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.95 | 3.7 | 1.51633 / 64.1 | element 1 |
| 2 | -72.95 | 1.8 | 1.62004 / 36.3 | element 2 |
| 3 | 348.158 | 9.18 | air |  |
| 4 | 126.664 | 2.3 | 1.49176 / 57.4 | element 3 |
| 5 | -289.338 | 40 | air | asphere |
| 6 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 7 | infinity | 1.5 | air |  |
| 8 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 9 | infinity | 5.8 | air |  |
| 10 | -93.62 | 4 | 1.49176 / 57.4 | element 4 |
| 11 | 93.62 | 14.83 | air | asphere |
| 12 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 13 | -10.075 | 0.7 | air | asphere |
| 14 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 15 | 25.294 | 0.2 | air |  |
| 16 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 17 | -15.26 | 0.5 | air |  |
| 18 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 19 | -75.123 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | 1.738E-07 |
| 11 | 0 | -1.2E-05 |
| 13 | -1 | -4.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| shift | tan 1° divided by the difference of the powers of surfaces 1 to 5 and of surfaces 1 to 3 (sideways shift of surfaces 4 and 5 for one degree) |  | 3.34 | mm | 0.02 | printed | table 4, condition (5), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
