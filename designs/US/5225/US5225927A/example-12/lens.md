# Zoom viewfinder, 0.48 to 1.35 times

- lens: US5225927A/example-12
- source: US5225927A
- example: Example 12 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 6 elements and 4 aspheric surfaces and shows the
scene 0.48 to 1.35 times as large as the bare eye sees it.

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
- Half field: 24 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d2 | d5 |
|---|---|---|---|
| 1 | 24 | 32.51 | 5.99 |
| 2 | 8 | 5.38 | 24.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.292 | 1.8 | 1.49186 / 57.4 | element 1, asphere |
| 2 | 32.878 | d2 | air |  |
| 3 | 21.66 | 5 | 1.49186 / 57.4 | element 2, asphere |
| 4 | -7.769 | 2 | 1.80518 / 25.4 | element 3 |
| 5 | -12.047 | d5 | air |  |
| 6 | 14.072 | 3 | 1.49186 / 57.4 | element 4 |
| 7 | 10.481 | 22.7 | air |  |
| 8 | 15.44 | 42 | 1.49186 / 57.4 | element 5 |
| 9 | infinity | 2.5 | air |  |
| 10 | 12.765 | 5.4 | 1.49186 / 57.4 | element 6, asphere |
| 11 | 78.585 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -3.4786192 | 0 | -4.1446806E-07 | 4.437658E-09 |
| 3 | -1.7642562 | -4.2529237E-05 | 3.0444362E-07 | 1.2533558E-08 |
| 10 | 0.30562449 | 7.9880176E-05 | 1.0716974E-07 | 6.0035087E-09 |
| 11 | 0 | 2.3461768E-04 | 4.435336E-07 | 1.9874932E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence_1 | convergence of the light that leaves the finder | paraxial, position 1 | 0 | 1/m | 0.05 | printed | text.md: the ocular system turns the light "into afocal rays" |
| convergence_2 | convergence of the light that leaves the finder | paraxial, position 2 | 0 | 1/m | 0.05 | printed | text.md: the ocular system turns the light "into afocal rays" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.480, 1.350 in the positions 1 to 2; the
  light reaches the eye with 0.00 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The first and last positions are the two ends that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
