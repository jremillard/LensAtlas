# Zoom viewfinder with real image, 0.33 to 0.9 times

- lens: US6101030A/embodiment-3
- source: US6101030A
- example: Third embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 32.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder". It has 4 elements and 4 aspheric surfaces and shows the scene 0.33 to 0.9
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
| 1 | 32.29 | 8.18575 | 5.27357 | 1.20018 |
| 2 | 20.02 | 2.09201 | 5.75266 | 6.81482 |
| 3 | 11.86 | 1.04875 | 0.85165 | 12.7591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.0551 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 7.2683 | d2 | air |  |
| 3 | 5.5692 | 3.588 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 10.447 | d4 | air |  |
| 5 | 13.1537 | 3.5121 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -9.5776 | d6 | air |  |
| 7 | infinity | 13.75 | 1.52542 / 55.78 | prism, drawn straight |
| 8 | infinity | 2.5529 | air |  |
| 9 | infinity | -1 | air |  |
| 10 | 11.6047 | 29.5 | 1.52542 / 55.78 | prism, drawn straight |
| 11 | infinity | 2.3657 | air |  |
| 12 | 14.8811 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 13 | -36.1329 | 16.5 | air |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.00029818 | -4.3284E-06 | 4.6673E-07 | -1.2519E-08 |
| 3 | 0 | -0.00093192 | 6.7272E-05 | -1.1702E-05 | 5.1686E-07 |
| 5 | 0 | -0.00039469 | -2.4546E-05 | 2.6062E-06 | -4.7309E-08 |
| 12 | 0 | -9.7128E-05 | 5.0576E-06 | -2.7701E-07 | 4.8685E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.33 |  | 0.01 | printed | Third embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.55 |  | 0.01 | printed | Third embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.9 |  | 0.01 | printed | Third embodiment in text.md |
| f_e | focal length of surfaces 10 to 13 |  | 21.7 | mm | 0.442 | printed | text of the embodiment in text.md |
| f_2 | focal length of surfaces 3 to 4 |  | 19.56 | mm | 0.078 | printed | text of the embodiment in text.md |
| f_3 | focal length of surfaces 5 to 6 |  | 11.86 | mm | 0.047 | printed | text of the embodiment in text.md |
| f_123W | focal length of the objective, surfaces 1 to 6, position 1 |  | 7.4 | mm | 0.0592 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.332, 0.545, 0.896 in the positions 1 to 3;
  the light reaches the eye with -0.50 to -0.48 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- Surfaces 7 to 8 and 10 to 11 are the prisms that turn the picture upright, drawn straight. The
  front face of the second prism (surface 10) is curved and belongs to the eyepiece.
- Surface 9 is the plane of the field frame. It lies behind surface 10 on paper: the picture falls
  inside the prism, so the distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
