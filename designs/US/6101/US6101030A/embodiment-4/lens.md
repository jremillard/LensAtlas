# Zoom viewfinder with real image, 0.36 to 0.98 times

- lens: US6101030A/embodiment-4
- source: US6101030A
- example: Fourth embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 30.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder". It has 4 elements and 5 aspheric surfaces and shows the scene 0.36 to 0.98
times as large as the bare eye sees it.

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
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 30.39 | 8.27539 | 5.44463 | 1.19999 |
| 2 | 18.24 | 2.4455 | 5.77575 | 6.69877 |
| 3 | 10.93 | 0.91166 | 0.92008 | 13.08826 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.9588 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 11.2246 | d2 | air |  |
| 3 | 8.921 | 2.7853 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 64.3493 | d4 | air |  |
| 5 | 17.2303 | 3.504 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.8299 | d6 | air | asphere |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 3.4668 | air |  |
| 9 | infinity | 1 | air |  |
| 10 | 10.7359 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 1.0862 | air |  |
| 12 | 10.602 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 13 | 1271.8124 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.00090703 | -4.1935E-06 | 1.8828E-06 | -3.7521E-08 |
| 3 | 0 | -0.00067595 | 7.1527E-06 | 1.5114E-07 | -9.4091E-09 |
| 5 | 0 | -0.00084632 | 3.1577E-05 | -1.95E-06 | -1.5774E-08 |
| 6 | 0 | -0.00027925 | 1.2809E-05 | -1.2386E-06 | 0 |
| 12 | 0 | -0.00018598 | 3.6333E-06 | -1.5762E-07 | 2.6191E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.36 |  | 0.01 | printed | Fourth embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6 |  | 0.0101 | printed | Fourth embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.98 |  | 0.01 | printed | Fourth embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 20.69 | mm | 0.083 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 13.28 | mm | 0.053 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.359, 0.591, 0.971 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation; the
  mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the radius of surface 13 is 1271.8124; LensAtlas had 1271.812 before,
  because a digit was lost in reading. Text of the patent.
