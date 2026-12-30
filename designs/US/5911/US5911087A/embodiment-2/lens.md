# Zoom viewfinder, 0.27 to 0.48 times

- lens: US5911087A/embodiment-2
- source: US5911087A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd. from the patent "Camera finder system". It
has 5 elements and 3 aspheric surfaces and shows the scene 0.27 to 0.48 times as large as the bare
eye sees it.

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
- Half field: 26.65 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 26.65 | 6.209 | 2 | 9.084 |
| 2 | 18.55 | 2.87 | 7.622 | 6.809 |
| 3 | 14.2 | 0.6 | 12.504 | 4.184 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.206 | 1 | 1.49176 / 57.4 | element 1 |
| 2 | 13.039 | d2 | air |  |
| 3 | 9.413 | 3.19 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -15.461 | d4 | air |  |
| 5 | -7.904 | 2.67 | 1.49176 / 57.4 | element 3 |
| 6 | -5.08 | d6 | air | asphere |
| 7 | infinity | 1.5 | 1.5168 / 64.2 | plate or prism, drawn straight |
| 8 | infinity | 4 | air |  |
| 9 | infinity | 4 | air |  |
| 10 | infinity | 21.23 | 1.49176 / 57.4 | element 4 |
| 11 | -42.751 | 19.52 | air |  |
| 12 | 24.619 | 4.5 | 1.49176 / 57.4 | element 5, asphere |
| 13 | -1776.3 | 20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.8560357691 | -2.870704535885E-05 | -7.010325154469E-05 | 3.557804500783E-06 | -8.269163951382E-08 |
| 6 | -2.654416209 | -1.134320521804E-03 | 2.573407074869E-05 | -1.654425508852E-07 | -4.237697419882E-09 |
| 12 | -30.5904041733 | 1.836437743941E-04 | -8.559254289816E-07 | -3.608959124944E-08 | 5.277485472033E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.27 |  | 0.008 | printed | Embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.48 |  | 0.008 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.271, 0.364, 0.474 in the positions 1 to 3;
  the light reaches the eye with 0.00 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
