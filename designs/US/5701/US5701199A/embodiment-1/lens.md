# Zoom viewfinder, 0.4 to 1.25 times

- lens: US5701199A/embodiment-1
- source: US5701199A
- example: Numerical data, embodiment 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 6 aspheric surfaces and shows the scene
0.4 to 1.25 times as large as the bare eye sees it.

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
- Half field: 25.26 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.26 | 12.52 | 1.61 | 1.4 |
| 2 | not given | 5.69 | 2.39 | 7.46 |
| 3 | 7.53 | 2.45 | 5.69 | 7.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.601 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 13.673 | d2 | air |  |
| 3 | 6.911 | 2.96 | 1.5254 / 56.25 | element 2, asphere |
| 4 | -8.185 | d4 | air | asphere |
| 5 | 78.215 | 1.5 | 1.58423 / 30.49 | element 3 |
| 6 | 9.56 | d6 | air | asphere |
| 7 | -85.47 | 16.5 | 1.5254 / 56.25 | element 4, asphere |
| 8 | infinity | 1 | air |  |
| 9 | 11.665 | 29.5 | 1.5254 / 56.25 | element 5 |
| 10 | infinity | 1.26 | air |  |
| 11 | 14.195 | 2.59 | 1.5254 / 56.25 | element 6 |
| 12 | -48.597 | 18.52 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.2699E-04 | 7.5877E-06 | -2.6301E-06 | 1.4955E-07 |
| 3 | 0 | -7.1635E-04 | 1.8507E-06 | 9.1221E-08 | 0 |
| 4 | 0 | 6.2095E-04 | 3.5155E-07 | -4.2769E-09 | 1.1639E-08 |
| 6 | 0 | 2.278E-04 | 6.8879E-06 | 5.4519E-07 | 0 |
| 7 | 0 | -3.9989E-04 | 5.1943E-05 | -3.2392E-06 | 1.007E-07 |
| 12 | 0 | 2.1665E-05 | 5.1498E-06 | -1.7691E-07 | 2.4583E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.25 |  | 0.0125 | printed | Numerical data, embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.397, 0.819, 1.248 in the positions 1 to 3;
  the light reaches the eye with -0.47 to -0.05 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
