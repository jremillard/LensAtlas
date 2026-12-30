# Zoom viewfinder, 0.4 to 1.2 times

- lens: US5701199A/embodiment-4
- source: US5701199A
- example: Numerical data, embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 6 aspheric surfaces and shows the scene
0.4 to 1.2 times as large as the bare eye sees it.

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
- Half field: 24.98 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 24.98 | 11.51 | 1.04 | 2.32 | 0.9 |
| 2 | not given | 5.45 | 1.39 | 7.16 | 1.78 |
| 3 | 7.82 | 2.56 | 4.87 | 6.34 | 2.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.299 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 8.388 | d2 | air |  |
| 3 | 6.291 | 3.19 | 1.5254 / 56.25 | element 2, asphere |
| 4 | -7.764 | d4 | air | asphere |
| 5 | -240.483 | 1.01 | 1.58423 / 30.49 | element 3 |
| 6 | 15.811 | d6 | air | asphere |
| 7 | -27.856 | 1 | 1.5254 / 56.25 | element 4, asphere |
| 8 | 72.853 | d8 | air |  |
| 9 | infinity | 14.07 | 1.52542 / 55.78 | plate or prism, drawn straight |
| 10 | infinity | 1 | air |  |
| 11 | 10.828 | 29.5 | 1.5254 / 56.25 | element 5 |
| 12 | infinity | 1.38 | air |  |
| 13 | 12.864 | 3 | 1.52542 / 55.78 | element 6 |
| 14 | -77.145 | 18.97 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9825E-04 | -1.2639E-05 | 5.0562E-07 | 3.6103E-08 |
| 3 | 0 | -8.1485E-04 | -9.3362E-06 | 3.6077E-07 | -1.9098E-08 |
| 4 | 0 | 5.3646E-04 | -6.5469E-06 | 5.459E-07 | -1.2488E-08 |
| 6 | 0 | 3.0632E-04 | 2.1447E-06 | 8.6402E-08 | 1.6536E-07 |
| 7 | 0 | 4.0208E-05 | -1.1078E-04 | 1.3655E-05 | -8.0948E-07 |
| 14 | 0 | 1.0734E-04 | -1.9914E-07 | -1.8102E-08 | 8.7507E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.2 |  | 0.012 | printed | Numerical data, embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.394, 0.791, 1.193 in the positions 1 to 3;
  the light reaches the eye with -0.16 to 0.46 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints the term G of surface 3 with 10^7. It must be 10^-7: the minus sign of the power
  was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
