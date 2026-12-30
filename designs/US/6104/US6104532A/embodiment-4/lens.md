# Zoom viewfinder, 0.35 to 1.05 times

- lens: US6104532A/embodiment-4
- source: US6104532A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 5 elements and 6 aspheric surfaces and shows the scene
0.35 to 1.05 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 30.1 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 30.1 | 10.1 | 1 | 14 |
| 2 | 16.3 | 5.17518 | 2.33955 | 15 |
| 3 | 9.1 | 1.73519 | 5.36481 | 14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.8091 | 1.2 | 1.58423 / 30.49 | element 1 |
| 2 | 7.7971 | d2 | air | asphere |
| 3 | 4.475 | 2.5 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -4.9908 | d4 | air | asphere |
| 5 | -39.9198 | 1.2 | 1.58423 / 30.49 | element 3 |
| 6 | 4.3385 | d6 | air | asphere |
| 7 | 13.1734 | 2.8 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -12.8551 | 1 | air |  |
| 9 | infinity | 32.5 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 1.5 | air |  |
| 11 | 17.2118 | 2.004 | 1.49241 / 57.66 | element 5, asphere |
| 12 | -36.2621 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.3843E-03 | 3.3521E-05 | 3.308E-06 |
| 3 | 0 | -2.4248E-03 | -6.9924E-05 | -3.3791E-06 |
| 4 | 0 | 2.7366E-03 | -1.0305E-04 | 1.5308E-06 |
| 6 | 0 | -1.7843E-03 | 4.2995E-04 | -5.0842E-05 |
| 7 | 0 | -1.1077E-03 | 4.8665E-05 | -8.9924E-07 |
| 11 | 0 | -9.0149E-05 | 3.3791E-06 | -7.6166E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35 |  | 0.006 | printed | Embodiment 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6 |  | 0.006 | printed | Embodiment 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.05 |  | 0.0105 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.351, 0.602, 1.051 in the positions 1 to 3;
  the light reaches the eye with -0.46 to -0.13 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The object distance is not printed. The object is taken at infinity.
- A flare stop in front of the zooming lenses cuts off stray light. It is not in the table: see the
  text.
- The table was read by an AI from the text of the patent and traced before it was taken.
