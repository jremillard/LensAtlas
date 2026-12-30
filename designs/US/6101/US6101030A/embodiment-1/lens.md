# Zoom viewfinder with real image, 0.34 to 0.93 times

- lens: US6101030A/embodiment-1
- source: US6101030A
- example: First embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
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
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 8.5709 | 5.17808 | 1.19998 |
| 2 | 1.94057 | 6.3369 | 6.67109 |
| 3 | 1.32797 | 0.83742 | 12.78317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.4985 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 8.6073 | d2 | air |  |
| 3 | 9.1569 | 2.1622 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 24.2323 | d4 | air |  |
| 5 | 19.7137 | 3.5339 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.2161 | d6 | air |  |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 4.5798 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 11.7766 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 1.6585 | air |  |
| 12 | 16.0424 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 13 | -30.6819 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9715E-05 | 2.813E-05 | -9.5257E-07 | 6.4364E-09 |
| 3 | 0 | 3.8604E-05 | 3.4138E-06 | -4.9997E-06 | 1.7803E-07 |
| 5 | 0 | -0.00061504 | -6.1442E-06 | 2.7676E-06 | -7.4064E-08 |
| 12 | 0 | -3.0164E-05 | -5.0477E-06 | -1.3172E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.34 |  | 0.01 | printed | First embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.57 |  | 0.01 | printed | First embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.93 |  | 0.01 | printed | First embodiment in text.md |
| f_e | focal length of surfaces 10 to 13 |  | 21.7 | mm | 0.237 | printed | text of the embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 28.54 | mm | 0.114 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 12.29 | mm | 0.049 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.342, 0.562, 0.924 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation; the
  mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame.
- The half fields of this embodiment are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
