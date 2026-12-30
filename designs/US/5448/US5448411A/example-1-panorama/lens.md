# Zoom viewfinder, 0.44 to 0.76 times

- lens: US5448411A/example-1-panorama
- source: US5448411A
- example: EXAMPLE 1, setting panorama in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus with a switch for panorama pictures. In the panorama setting the two
eyepiece lenses move and make the cropped picture larger. This is the panorama setting; it shows the
scene 0.44 to 0.76 times as large as the bare eye sees it.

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
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 7.988 | 9.275 | 0.594 | 4.419 | 7.085 |
| 2 | 20.8 | 3.674 | 9.034 | 5.263 | 4.419 | 7.085 |
| 3 | 16.9 | 2.846 | 5.894 | 8.727 | 4.419 | 7.085 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1642 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 5.5896 | d2 | air | asphere |
| 3 | 5.1152 | 1.804 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 6.5176 | d4 | air |  |
| 5 | 12.9197 | 3.25 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -18.4117 | d6 | air |  |
| 7 | 20.7611 | 20.5 | 1.49241 / 57.66 | element 4, asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | 18.0348 | 26 | 1.49241 / 57.66 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | 11.5542 | 6.563 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -26.8662 | d12 | air |  |
| 13 | 88.5447 | 1.062 | 1.58423 / 30.49 | element 7 |
| 14 | 20.4724 | 15.27 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.74E-04 | -2.8046E-05 | 1.5072E-06 | -5.5691E-08 |
| 3 | 0 | -4.2686E-04 | -1.1727E-04 | 8.6606E-06 | -2.8553E-07 |
| 5 | 0 | -2.4847E-04 | 5.4732E-05 | -7.3647E-06 | 3.6346E-07 |
| 7 | 0 | -2.098E-04 | 4.8279E-06 | -1.6306E-07 | -1.4031E-09 |
| 11 | 0 | -1.718E-04 | 8.4457E-07 | -1.9735E-08 | 8.9295E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.44 |  | 0.006 | printed | EXAMPLE 1, setting panorama in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6 |  | 0.006 | printed | EXAMPLE 1, setting panorama in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.76 |  | 0.0076 | printed | EXAMPLE 1, setting panorama in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.440, 0.595, 0.751 in the positions 1 to 3;
  the light reaches the eye with -0.44 to -0.33 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- This is the setting (b), panorama: the two lenses of the eyepiece have moved apart and enlarge the
  picture.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
