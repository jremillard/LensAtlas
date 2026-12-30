# Zoom viewfinder, 0.44 to 1.25 times

- lens: US5225927A/example-13
- source: US5225927A
- example: Example 13 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Real image type finder having cemented
lens with at least one resin lens element". It has 5 elements and 4 aspheric surfaces and shows the
scene 0.44 to 1.25 times as large as the bare eye sees it.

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
| 1 | 24 | 34.27 | 26.43 |
| 2 | 8 | 3.41 | 49.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.997 | 1.8 | 1.49186 / 57.4 | element 1, asphere |
| 2 | 37.168 | d2 | air |  |
| 3 | 31.229 | 5 | 1.49186 / 57.4 | element 2, asphere |
| 4 | -8.709 | 2 | 1.76182 / 26.6 | element 3 |
| 5 | -13.646 | d5 | air |  |
| 6 | 23.094 | 3.5 | 1.49186 / 57.4 | element 4 |
| 7 | -38.215 | 5.98 | air |  |
| 8 | infinity | 42 | 1.49186 / 57.4 | plate or prism, drawn straight |
| 9 | infinity | 2.5 | air |  |
| 10 | 12.765 | 5.4 | 1.49186 / 57.4 | element 5, asphere |
| 11 | 78.585 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -13.583084 | 0 | -3.0601014E-08 | 2.3170581E-10 |
| 3 | -1.7491622 | -4.2876354E-05 | -5.4144467E-07 | 1.9052631E-08 |
| 10 | -0.042281364 | 3.4093967E-05 | 4.7647145E-08 | 2.7093303E-09 |
| 11 | 0 | 1.5206411E-04 | -6.446925E-08 | 6.1256717E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence_1 | convergence of the light that leaves the finder | paraxial, position 1 | 0 | 1/m | 0.05 | printed | text.md: the ocular system turns the light "into afocal rays" |
| convergence_2 | convergence of the light that leaves the finder | paraxial, position 2 | 0 | 1/m | 0.05 | printed | text.md: the ocular system turns the light "into afocal rays" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.444, 1.249 in the positions 1 to 2; the
  light reaches the eye with -0.01 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The table prints an "eye ring" (exit pupil) of 4 mm diameter, but not its place. The prism is
  drawn straight; it turns the picture upright.
- The first and last positions are the two ends that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
