# Zoom viewfinder, 0.35 to 0.64 times

- lens: US5581400A/embodiment-2
- source: US5581400A
- example: Numerical data, embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Finder optical system with
low-hygroscopic organic material". It has 5 elements and 4 aspheric surfaces and shows the scene
0.35 to 0.64 times as large as the bare eye sees it.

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
- Half field: 27.75 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 |
|---|---|---|---|
| 1 | 27.75 | 8.0275 | 0.9954 |
| 2 | 20.8 | 5.8273 | 2.5452 |
| 3 | 14.8 | 3.8581 | 5.0819 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.4731 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.8006 | d2 | air | asphere |
| 3 | 6.0446 | 2.965 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -6.1606 | d4 | air |  |
| 5 | 16.3537 | 1 | 1.58423 / 30.49 | element 3 |
| 6 | 6.0935 | 14 | air | asphere |
| 7 | 11.8939 | 2.806 | 1.49241 / 57.66 | element 4 |
| 8 | -22.1551 | 1 | air |  |
| 9 | infinity | 32.5 | 1.5254 / 56.25 | plate or prism, drawn straight |
| 10 | infinity | 1.971 | air |  |
| 11 | 17.2118 | 2.004 | 1.49241 / 57.66 | element 5, asphere |
| 12 | -36.2612 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.4081E-03 | 1.6586E-04 | -1.1584E-05 |
| 3 | 0 | -2.0058E-03 | 2.5504E-05 | -2.1081E-06 |
| 6 | 0 | 9.1304E-04 | 2.5504E-05 | -3.4333E-06 |
| 11 | 0 | -9.0149E-05 | 3.3791E-06 | -7.6166E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35 |  | 0.006 | printed | Numerical data, embodiment 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.46 |  | 0.006 | printed | Numerical data, embodiment 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.64 |  | 0.0064 | printed | Numerical data, embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.351, 0.462, 0.643 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints -0.5 diopter.
- The table was read by an AI from the text of the patent and traced before it was taken.
