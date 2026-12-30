# Zoom viewfinder, 0.46 to 1.22 times

- lens: US5225927A/example-10
- source: US5225927A
- example: Example 10 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 9 elements and 5 aspheric surfaces and shows the
scene 0.46 to 1.22 times as large as the bare eye sees it.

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
| 1 | 26.3 | 0.8 | 8.47 | 0.5 |
| 2 | 9.9 | 5.23 | 0.5 | 4.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.773 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 12.852 | 4.3 | 1.49186 / 57.4 | element 2 |
| 3 | -18.695 | d3 | air | asphere |
| 4 | -11.352 | 1.5 | 1.49186 / 57.4 | element 3 |
| 5 | 3.096 | 1.55 | air | asphere |
| 6 | 5.574 | 2.05 | 1.49186 / 57.4 | element 4 |
| 7 | 12.017 | d7 | air |  |
| 8 | 9.88 | 1.5 | 1.58547 / 29.9 | element 5 |
| 9 | 5 | 2.33 | 1.49186 / 57.4 | element 6 |
| 10 | -6.878 | d10 | air | asphere |
| 11 | -12.373 | 7.5 | 1.49186 / 57.4 | element 7 |
| 12 | -12 | 12.72 | air |  |
| 13 | 10.285 | 27.3 | 1.49186 / 57.4 | element 8 |
| 14 | infinity | 0.2 | air |  |
| 15 | 20.308 | 2.55 | 1.49186 / 57.4 | element 9, asphere |
| 16 | -17.71 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.41984 | 0 |
| 3 | -0.99918 | 7.95094E-07 |
| 5 | -0.89834 | 4.87043E-05 |
| 10 | -1.44515 | 1.47519E-05 |
| 15 | -6.15705 | 2.67258E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence_1 | convergence of the light that leaves the finder | paraxial, position 1 | 0 | 1/m | 1.3 | printed | text.md: the ocular system turns the light "into afocal rays" |
| convergence_2 | convergence of the light that leaves the finder | paraxial, position 2 | 0 | 1/m | 1.3 | printed | text.md: the ocular system turns the light "into afocal rays" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.463, 1.215 in the positions 1 to 2; the
  light reaches the eye with -1.21 to -0.75 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The first and last positions are the two ends that the table prints.
- Position 2, space 10: the patent prints 4.4. The three moving spaces of position 1 add up to 9.77,
  and 4.04 gives the same sum in position 2, so a zero was lost. The light then leaves with nearly
  the same convergence in both positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
