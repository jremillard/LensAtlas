# Zoom viewfinder, 0.46 to 1.20 times

- lens: US5225927A/example-5
- source: US5225927A
- example: Example 5 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 8 elements and 1 aspheric surface and shows the
scene 0.46 to 1.20 times as large as the bare eye sees it.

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
- Half field: 26.2 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d3 | d5 | d8 |
|---|---|---|---|---|
| 1 | 26.2 | 0.61 | 13.51 | 0.5 |
| 2 | 9.7 | 6.22 | 6 | 2.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.53 | 1.5 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 9.317 | 3.88 | 1.56873 / 63.1 | element 2 |
| 3 | 141.455 | d3 | air |  |
| 4 | 2411.715 | 1.5 | 1.804 / 46.6 | element 3 |
| 5 | 5.32 | d5 | air |  |
| 6 | 7.346 | 1 | 1.80518 / 25.4 | element 4 |
| 7 | 3.973 | 2 | 1.53172 / 48.9 | element 5 |
| 8 | -7.804 | d8 | air |  |
| 9 | -6.613 | 2 | 1.51633 / 64.1 | element 6 |
| 10 | -7.534 | 15.84 | air |  |
| 11 | 9.421 | 30.48 | 1.51633 / 64.1 | element 7 |
| 12 | infinity | 0.2 | air |  |
| 13 | 36.476 | 2.5 | 1.7725 / 49.6 | element 8 |
| 14 | -28.483 | 15 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.2573601 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece_ratio | radius of surface 11 divided by the focal length of the eyepiece (surfaces 11 to 14) |  | 0.446 |  | 0.003 | printed | printed as r_e1/f_e below Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.460, 1.200 in the positions 1 to 2; the
  light reaches the eye with 0.01 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The first and last positions are the two ends that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
