# Zoom viewfinder, 0.4 to 1.31 times

- lens: US5701199A/embodiment-2
- source: US5701199A
- example: Numerical data, embodiment 2 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 7 elements and 5 aspheric surfaces and shows the scene
0.4 to 1.31 times as large as the bare eye sees it.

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
- Half field: 25.27 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|
| 1 | 25.27 | 11.15 | 0.85 | 1.52 |
| 2 | not given | 4.48 | 1.99 | 7.04 |
| 3 | 7.2 | 1.37 | 5.05 | 7.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.644 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 9.2493 | d2 | air |  |
| 3 | 8.252 | 2.4 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -15.629 | 1.32 | air |  |
| 5 | 13.659 | 2.27 | 1.52542 / 55.78 | element 3 |
| 6 | -18.088 | d6 | air |  |
| 7 | -206.688 | 1 | 1.58423 / 30.49 | element 4, asphere |
| 8 | 7.8064 | d8 | air |  |
| 9 | -85.47 | 14.11 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 1 | air |  |
| 11 | 11.1556 | 29.5 | 1.52542 / 55.78 | element 6 |
| 12 | infinity | 1.23 | air |  |
| 13 | 15.865 | 2.1 | 1.52542 / 55.78 | element 7 |
| 14 | -35.808 | 19.77 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.5579E-06 | -6.7697E-07 | 3.6744E-07 | -7.7929E-09 |
| 3 | 0 | -3.882E-04 | 1.8834E-06 | -1.2252E-07 | 2.7435E-09 |
| 7 | 0 | -9.0161E-04 | -1.4727E-05 | -9.6743E-07 | 2.1504E-07 |
| 9 | 0 | 2.3128E-04 | -6.455E-06 | 3.402E-06 | -2.8334E-07 |
| 14 | 0 | 7.1279E-05 | -5.6787E-07 | 2.0894E-08 | -2.0813E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Numerical data, embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.31 |  | 0.0131 | printed | Numerical data, embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.396, 0.853, 1.316 in the positions 1 to 3;
  the light reaches the eye with -0.42 to 0.21 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints the term G of surface 7 with 10^7. It must be 10^-7: the minus sign of the power
  was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
