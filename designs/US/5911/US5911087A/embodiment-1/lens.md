# Zoom viewfinder, 0.26 to 0.76 times

- lens: US5911087A/embodiment-1
- source: US5911087A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd. from the patent "Camera finder system". It
has 5 elements and 4 aspheric surfaces and shows the scene 0.26 to 0.76 times as large as the bare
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
- Half field: 24.65 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 24.65 | 2.574 | 17.436 | 4.75 |
| 2 | 14 | 7.476 | 10.047 | 7.237 |
| 3 | 8.35 | 6.354 | 2.866 | 15.635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.49176 / 57.4 | element 1 |
| 2 | -16.95 | d2 | air | asphere |
| 3 | -12.78 | 1 | 1.49176 / 57.4 | element 2 |
| 4 | 9.33 | d4 | air | asphere |
| 5 | 12.18 | 3.24 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -12.04 | d6 | air |  |
| 7 | infinity | 11 | air |  |
| 8 | 12.93 | 4.5 | 1.49176 / 57.4 | element 4 |
| 9 | infinity | 4.5 | air |  |
| 10 | infinity | 25 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 11 | infinity | 14 | air |  |
| 12 | 38.188 | 2 | 1.49176 / 57.4 | element 5, asphere |
| 13 | -32.425 | 17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 1.4494155527 | 1.600382072755E-04 | 0 |
| 4 | -5.1498140041 | 0 | 0 |
| 5 | -7.7392812051 | 9.930074927172E-05 | -1.734751045049E-06 |
| 12 | -9.2706241988 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.26 |  | 0.008 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.76 |  | 0.008 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.254, 0.445, 0.767 in the positions 1 to 3;
  the light reaches the eye with 0.00 to 0.05 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
