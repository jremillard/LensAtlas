# Zoom viewfinder, 0.45 to 1.35 times

- lens: US5956178A/embodiment-3
- source: US5956178A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian variable magnification
viewfinder". It has 5 elements and 6 aspheric surfaces and shows the scene 0.45 to 1.35 times as
large as the bare eye sees it.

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
- Half field: 28.8 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 28.8 | 15.02375 | 1.03605 | 15.9809 |
| 2 | not given | 8.07125 | 1.66367 | 22.30579 |
| 3 | 8.75 | 2.54996 | 5.92033 | 23.57041 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.3344 | 1 | 1.58518 / 30.24 | element 1 |
| 2 | 15.2434 | d2 | air | asphere |
| 3 | 8.9953 | 3.4 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -8.3508 | d4 | air | asphere |
| 5 | 678.5465 | 1 | 1.58518 / 30.24 | element 3 |
| 6 | 13.5492 | d6 | air | asphere |
| 7 | 11.6282 | 3.3 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -48.7385 | 1.4069 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 8.39 | air |  |
| 11 | infinity | 15.24 | 1.5711 / 33.59 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 20.3196 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -20.3618 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5135 | -6.2909E-06 | 5.4406E-07 | 1.2603E-07 | -6.4029E-09 | 0 | 0 | 0 |
| 3 | -3.0127 | -7.6413E-05 | -2.5281E-05 | 3.5971E-07 | 1.0652E-08 | -3.4876E-09 | -2.7628E-10 | 1.0165E-11 |
| 4 | -4 | -7.421E-04 | -1.1141E-05 | 9.5019E-07 | -1.234E-07 | 0 | 0 | 0 |
| 6 | 8.5522 | -3.4374E-04 | -1.2112E-05 | 1.2917E-06 | -9.0813E-08 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.779 |  | 0.0078 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.35 |  | 0.0135 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.450, 0.779, 1.350 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- Misprints corrected: the index of the lens at surface 13 is printed as 1.4918 and taken as
  1.49108, as for the other lenses of this plastic; the finder then shows an image at -1.0 dioptre.
  A6 of surface 3 is printed as +2.5281 x 10^-5 and taken with a minus sign; the view is then sharp,
  as printed the light spreads 19 times as much.
- The table was read by an AI from the text of the patent and traced before it was taken.
