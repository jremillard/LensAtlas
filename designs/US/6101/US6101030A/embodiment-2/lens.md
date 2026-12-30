# Zoom viewfinder with real image, 0.34 to 0.93 times

- lens: US6101030A/embodiment-2
- source: US6101030A
- example: Second embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder". It has 4 elements and 4 aspheric surfaces and shows the scene 0.34 to 0.93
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
| 1 | 31.44 | 7.87633 | 5.13769 | 1.20329 |
| 2 | 19.44 | 1.98656 | 5.61205 | 6.61869 |
| 3 | 11.52 | 1.01435 | 0.82369 | 12.37927 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.193 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.9578 | d2 | air |  |
| 3 | 5.0366 | 3 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 8.5299 | d4 | air |  |
| 5 | 11.8781 | 3.5075 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.7941 | d6 | air |  |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 1.9015 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 11.4939 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 1.8484 | air |  |
| 12 | 13.1442 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 13 | -54.1081 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.00039468 | -1.8028E-05 | 1.2971E-06 | -3.121E-08 |
| 3 | 0 | -0.0010998 | 3.921E-05 | -6.8945E-06 | 2.3443E-07 |
| 5 | 0 | -0.00043783 | -1.3257E-05 | -1.0073E-07 | 7.4074E-08 |
| 12 | 0 | -0.00013099 | 6.2753E-06 | -3.1057E-07 | 5.0633E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.34 |  | 0.01 | printed | Second embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.57 |  | 0.01 | printed | Second embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.93 |  | 0.01 | printed | Second embodiment in text.md |
| f_e | focal length of surfaces 10 to 13 |  | 21.7 | mm | 0.242 | printed | text of the embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 19.46 | mm | 0.078 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 11.52 | mm | 0.046 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.342, 0.562, 0.923 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation; the
  mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame.
- The table was read by an AI from the text of the patent and traced before it was taken.
