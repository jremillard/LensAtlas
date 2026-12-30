# Zoom viewfinder, 0.46 to 1.20 times

- lens: US5225927A/example-8
- source: US5225927A
- example: Example 8 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 8 elements and 5 aspheric surfaces and shows the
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
- Half field: 26.3 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|
| 1 | 26.3 | 0.83 | 8.93 | 15.54 |
| 2 | 9.9 | 5.15 | 0.5 | 19.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.295 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 10.875 | 4.3 | 1.49186 / 57.4 | element 2 |
| 3 | -18.882 | d3 | air | asphere |
| 4 | -11.041 | 1.5 | 1.49186 / 57.4 | element 3 |
| 5 | 2.88 | 1.56 | air | asphere |
| 6 | 6.123 | 2.05 | 1.49186 / 57.4 | element 4 |
| 7 | 23.205 | d7 | air |  |
| 8 | 9.68 | 1.5 | 1.58547 / 29.9 | element 5 |
| 9 | 5 | 2.33 | 1.49186 / 57.4 | element 6 |
| 10 | -7.871 | d10 | air | asphere |
| 11 | 8.96 | 27.32 | 1.49186 / 57.4 | element 7 |
| 12 | infinity | 0.2 | air |  |
| 13 | 18.415 | 2.55 | 1.49186 / 57.4 | element 8, asphere |
| 14 | -18.21 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.6475739 | 0 |
| 3 | -0.99662223 | 1.0215282E-06 |
| 5 | -1.1043028 | -1.2343793E-05 |
| 10 | -1.4136083 | 2.1809394E-05 |
| 13 | -6.4268915 | -2.7092237E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece_ratio | radius of surface 11 divided by the focal length of the eyepiece (surfaces 11 to 14) |  | 0.46 |  | 0.003 | printed | printed as r_e1/f_e below Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.460, 1.199 in the positions 1 to 2; the
  light reaches the eye with -0.02 to 0.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The first and last positions are the two ends that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
