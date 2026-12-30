# Zoom viewfinder, 0.45 to 1.16 times

- lens: US5225927A/example-11
- source: US5225927A
- example: Example 11 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 8 elements and 5 aspheric surfaces and shows the
scene 0.45 to 1.16 times as large as the bare eye sees it.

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
- Half field: 26.6 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d2 | d6 | d9 |
|---|---|---|---|---|
| 1 | 9.8 | 5.51 | 1.12 | 6.1 |
| 2 | 26.6 | 1.37 | 10.32 | 1.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.96 | 1.49186 / 57.4 | element 1, asphere |
| 2 | -13.529 | d2 | air | asphere |
| 3 | -10.447 | 1.4 | 1.49186 / 57.4 | element 2 |
| 4 | 4.941 | 2.02 | air | asphere |
| 5 | 6.738 | 2.04 | 1.49186 / 57.4 | element 3 |
| 6 | 9.1 | d6 | air |  |
| 7 | 7.241 | 1.3 | 1.58547 / 29.9 | element 4 |
| 8 | 4.08 | 2.85 | 1.49186 / 57.4 | element 5 |
| 9 | -8.43 | d9 | air | asphere |
| 10 | -8.71 | 7.5 | 1.49186 / 57.4 | element 6 |
| 11 | -11.19 | 13.04 | air |  |
| 12 | infinity | 0.55 | 1.51633 / 64.1 | plate or prism, drawn straight |
| 13 | infinity | 0.3 | air |  |
| 14 | 10.2 | 27.13 | 1.49186 / 57.4 | element 7 |
| 15 | infinity | 0.2 | air |  |
| 16 | 12.402 | 2.5 | 1.49186 / 57.4 | element 8, asphere |
| 17 | -42.685 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.27E-05 | -2.19E-06 | 4.25E-08 |
| 2 | -0.616 | 9.55E-05 | -2.507E-06 | 4.33E-08 |
| 4 | -1.025 | 0 | 0 | 0 |
| 9 | -3.092 | 0 | 3.9E-06 | 0 |
| 16 | -6.24 | 2.63E-04 | -2.77E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence_1 | convergence of the light that leaves the finder | paraxial, position 1 | 0 | 1/m | 1.3 | printed | text.md: the ocular system turns the light "into afocal rays" |
| convergence_2 | convergence of the light that leaves the finder | paraxial, position 2 | 0 | 1/m | 1.3 | printed | text.md: the ocular system turns the light "into afocal rays" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 1.161, 0.452 in the positions 1 to 2; the
  light reaches the eye with -0.90 to -0.50 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The table prints the spaces first for the strong end and then for the weak end, but the field the
  other way round. The calculated magnifications prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.
