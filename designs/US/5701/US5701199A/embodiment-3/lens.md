# Zoom viewfinder, 0.4 to 1.3 times

- lens: US5701199A/embodiment-3
- source: US5701199A
- example: Numerical data, embodiment 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 5 aspheric surfaces and shows the scene
0.4 to 1.3 times as large as the bare eye sees it.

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
- Half field: 25.29 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.29 | 12.99 | 1.4 | 1.63 |
| 2 | not given | 5.38 | 2.46 | 6.47 |
| 3 | 7.29 | 2.06 | 6.59 | 5.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.113 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 8.969 | d2 | air |  |
| 3 | 6.466 | 3.62 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -8.138 | d4 | air | asphere |
| 5 | 145.97 | 1.23 | 1.58423 / 30.49 | element 3 |
| 6 | 11.317 | d6 | air | asphere |
| 7 | -23.911 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 1 | air |  |
| 9 | 10.135 | 29.5 | 1.52542 / 55.78 | element 5 |
| 10 | infinity | 1.39 | air |  |
| 11 | 13.025 | 2.82 | 1.52542 / 55.78 | element 6 |
| 12 | -72.228 | 19 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.0704E-04 | -6.1546E-06 | -3.5608E-09 | 6.9153E-09 |
| 4 | 0 | 4.3127E-04 | -2.0643E-06 | -2.1029E-07 | 9.8903E-09 |
| 6 | 0 | 6.214E-04 | 5.0089E-05 | -1.2276E-06 | 3.9443E-07 |
| 7 | 0 | 2.7347E-04 | -3.7465E-05 | 1.4251E-05 | -1.4453E-06 |
| 12 | 0 | 8.4959E-05 | 2.9428E-06 | -2.0828E-07 | 4.2428E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.3 |  | 0.013 | printed | Numerical data, embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 7 is printed as 1.58542; 1.52542 is used, the index of the same plastic (Abbe
  number 55.78) at all other surfaces: with it the printed magnifications 0.4 and 1.3 follow exactly
  and the light leaves the finder with -0.47 to -0.05 diopters, the same as in embodiment 1. As
  printed it would be -2.1 diopters.
- Calculated for an object at infinity: magnifications 0.400, 0.850, 1.298 in the positions 1 to 3;
  the light reaches the eye with -0.47 to -0.05 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
