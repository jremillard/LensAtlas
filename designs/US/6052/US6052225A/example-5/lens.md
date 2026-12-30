# Zoom viewfinder, 0.324 to 1.056 times

- lens: US6052225A/example-5
- source: US6052225A
- example: Example 5 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification viewfinder". It
has 6 elements and 4 aspheric surfaces and shows the scene 0.324 to 1.056 times as large as the bare
eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 31.8 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d6 | d10 |
|---|---|---|---|---|
| 1 | 31.8 | 12.19 | 5.23 | 2.46 |
| 2 | not given | 5.67 | 1.76 | 12.46 |
| 3 | 10 | 1.82 | 1.68 | 16.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 | plate or prism, drawn straight |
| 2 | infinity | 1.5 | air |  |
| 3 | -22.54 | 1 | 1.49171 / 57.4 | element 1, asphere |
| 4 | 13.22 | d4 | air |  |
| 5 | -5.82 | 1 | 1.80518 / 25.4 | element 2 |
| 6 | -13.75 | d6 | air |  |
| 7 | 13.36 | 1.5 | 1.49171 / 57.4 | element 3, asphere |
| 8 | -38.61 | 0.2 | air |  |
| 9 | -132.15 | 2.2 | 1.49171 / 57.4 | element 4 |
| 10 | -6.51 | d10 | air | asphere |
| 11 | -166.58 | 21.2 | 1.49171 / 57.4 | element 5 |
| 12 | -14.16 | 1 | air |  |
| 13 | infinity | 0.15 | 1.49171 / 57.4 | plate or prism, drawn straight |
| 14 | infinity | 0.4 | 1.523 / 58.6 | plate or prism, drawn straight |
| 15 | infinity | 0.4 | 1.523 / 58.6 | plate or prism, drawn straight |
| 16 | infinity | 0.15 | 1.49171 / 57.4 | plate or prism, drawn straight |
| 17 | infinity | 16.12 | air |  |
| 18 | 12.8 | 3 | 1.49171 / 57.4 | element 6, asphere |
| 19 | -24.22 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 3.631E-04 | -2.684E-06 |
| 7 | 0 | -9.115E-04 | -3.392E-05 |
| 10 | 0 | 2.456E-04 | -1.984E-05 |
| 18 | 0 | -1.4E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.324 |  | 0.006 | printed | Example 5 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.784 |  | 0.0078 | printed | Example 5 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.056 |  | 0.0106 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.324, 0.784, 1.056 in the positions 1 to 3;
  the light reaches the eye with -0.94 to -0.65 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.98, -0.87, -1.02 diopters.
- The list of aspheric terms names "R 8" for the terms 2.456 x 10^-4 and -1.984 x 10^-5. They are
  taken for surface 10, the last face of the moving group, as in example 6; real rays through the
  eye then agree better at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
