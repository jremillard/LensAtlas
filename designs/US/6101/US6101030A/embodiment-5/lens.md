# Zoom viewfinder with real image, 0.34 to 0.93 times

- lens: US6101030A/embodiment-5
- source: US6101030A
- example: Fifth embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.55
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
| 1 | 31.55 | 7.58312 | 4.80557 | 1.20438 |
| 2 | 19.52 | 1.34064 | 5.7585 | 6.49392 |
| 3 | 11.5 | 1.02969 | 0.74445 | 11.81893 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.1932 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.9597 | d2 | air |  |
| 3 | 4.6704 | 3 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 6.5577 | d4 | air |  |
| 5 | 10.2805 | 2.9556 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.5709 | d6 | air |  |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 1.8837 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 11.0941 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 1.8404 | air |  |
| 12 | 13.2336 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 13 | -52.5839 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.00036216 | -2.1729E-05 | 1.7968E-06 | -4.5886E-08 |
| 3 | 0 | -0.0010079 | -6.5869E-06 | -3.976E-06 | 7.7143E-08 |
| 5 | 0 | -0.00063934 | 1.6565E-05 | -1.9303E-06 | 1.7487E-07 |
| 12 | 0 | -0.00013789 | 6.2661E-06 | -3.3805E-07 | 6.1695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.34 |  | 0.01 | printed | Fifth embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.57 |  | 0.01 | printed | Fifth embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.93 |  | 0.01 | printed | Fifth embodiment in text.md |
| f_e | focal length of surfaces 10 to 13 |  | 21.7 | mm | 0.251 | printed | text of the embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 21.62 | mm | 0.086 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 10.59 | mm | 0.042 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.342, 0.562, 0.923 in the positions 1 to 3;
  the light reaches the eye with -0.50 diopters. The picture is upside down in the calculation; the
  mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame.
- The labels of r_9, d_9 and r_10 are mixed up in the text (d_9 = infinity, r_9 = 0, d_10 =
  11.0941). They were put in order as in the other embodiments.
- The text of the fifth embodiment prints f_2 = 23.4 and f_3 = 12.02, the sixth 21.62 and 10.59. The
  tables show that the two pairs are exchanged: these numbers belong to the other embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
