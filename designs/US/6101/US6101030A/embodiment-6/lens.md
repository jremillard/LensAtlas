# Zoom viewfinder with real image, 0.35 to 0.94 times

- lens: US6101030A/embodiment-6
- source: US6101030A
- example: Sixth embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder". It has 4 elements and 4 aspheric surfaces and shows the scene 0.35 to 0.94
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
| 1 | 31.42 | 8.46461 | 5.2255 | 1.2 |
| 2 | 18.92 | 2.03837 | 6.18202 | 6.66972 |
| 3 | 11.2 | 0.98527 | 1.24109 | 12.66375 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6607 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 11.0203 | d2 | air |  |
| 3 | 5.8847 | 2.3249 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 10.4609 | d4 | air |  |
| 5 | 13.325 | 3.5147 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.7252 | d6 | air |  |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 3.1316 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 9.744 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 1.7386 | air |  |
| 12 | 12.1218 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 13 | -85.0138 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.00037011 | 9.0151E-06 | -5.794E-07 | 1.122E-08 |
| 3 | 0 | -0.00069 | -2.7618E-05 | 1.0024E-06 | -3.7851E-08 |
| 5 | 0 | -0.00060036 | 6.5626E-06 | -1.4607E-07 | 9.3357E-09 |
| 12 | 0 | -0.00013413 | 3.6868E-06 | -1.836E-07 | 2.8487E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.35 |  | 0.01 | printed | Sixth embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.57 |  | 0.01 | printed | Sixth embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.94 |  | 0.01 | printed | Sixth embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 23.4 | mm | 0.094 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 12.02 | mm | 0.048 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.344, 0.569, 0.937 in the positions 1 to 3;
  the light reaches the eye with -0.69 to -0.34 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame.
- The text of the fifth embodiment prints f_2 = 23.4 and f_3 = 12.02, the sixth 21.62 and 10.59. The
  tables show that the two pairs are exchanged: these numbers belong to the other embodiment.
- In the other embodiments the light reaches the eye with -0.50 diopters at every position. Here it
  drifts a little; no single wrong digit explains that.
- The table was read by an AI from the text of the patent and traced before it was taken.
