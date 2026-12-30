# Compact camera lens with wide converter

- lens: US8743468B2/embodiment-1
- source: US8743468B2
- example: Embodiment 1, in text.md
- type: camera lens, wide-angle
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide converter of three lenses by Samsung in front of a camera lens (surfaces 7 to 25). It makes
the focal length 0.765 times as long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.558 | 2.4 | 1.834 / 37.4 | element 1 |
| 2 | 33.632 | 11.8 | air |  |
| 3 | 101.553 | 2.4 | 1.713 / 53.9 | element 2 |
| 4 | 41.095 | 7.2 | air |  |
| 5 | 35.893 | 11.2 | 1.620 / 36.3 | element 3 |
| 6 | -743.061 | 7.8 | air |  |
| 7 | 30.553 | 0.9 | 1.923 / 20.8 | element 4 |
| 8 | 19.879 | 4.12 | 1.883 / 40.8 | element 5 |
| 9 | 149.576 | 0.74 | air |  |
| 10 | 199.982 | 1.25 | 1.805 / 40.9 | element 6, asphere |
| 11 | 6.17 | 3.8 | air | asphere |
| 12 | -27.391 | 0.6 | 1.883 / 40.8 | element 7 |
| 13 | 27.391 | 0.78 | air |  |
| 14 | 18.959 | 2.06 | 1.923 / 20.8 | element 8 |
| 15 | -79.126 | 13.03 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 8.306 | 2.4 | 1.740 / 49.0 | element 9, asphere |
| 18 | -23.519 | 0.99 | air | asphere |
| 19 | 15.081 | 1.6 | 1.487 / 70.4 | element 10 |
| 20 | -28.768 | 0.5 | 1.847 / 23.7 | element 11 |
| 21 | 6.998 | 0.94 | air |  |
| 22 | -28.108 | 1.55 | 1.497 / 81.6 | element 12 |
| 23 | -7.455 | 3.7 | air |  |
| 24 | 11.079 | 1.9 | 1.805 / 40.9 | element 13, asphere |
| 25 | 20.77 | 4 | air | asphere |
| 26 | infinity | 0.3 | 1.517 / 64.1 | filter |
| 27 | infinity | 0.3 | air |  |
| 28 | infinity | 0.5 | 1.517 / 64.1 | filter |
| 29 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1 | 5.453286E-05 | -1.446562E-06 | 1.340401E-08 | -4.558549E-11 |
| 11 | -0.252682 | 4.300082E-05 | 1.174841E-06 | -9.883407E-08 | -7.696357E-10 |
| 17 | -0.168485 | -1.546457E-04 | 2.409356E-06 | -4.319453E-08 | 0 |
| 18 | -0.234634 | 2.984024E-04 | 2.96702E-07 | -2.766867E-08 | 0 |
| 24 | 0.145844 | -7.035462E-05 | 2.048205E-06 | -2.05324E-08 | 0 |
| 25 | -0.912171 | -1.587416E-05 | 1.665169E-06 | -1.645959E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length divided by the focal length of surfaces 7 to 29 alone |  | 0.765 |  | 0.004 | printed | the table of the conditions, WEFL/EFL |
| bf | paraxial image distance from the last surface |  | 0.6 | mm | 0.45 | printed | embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print focal length, F-number or field. The table gives 3.99 mm with the
  converter and 5.21 mm without it.
- For a distant object the light comes together sharply 0.36 mm in front of the printed image plane,
  in all three embodiments. The converter is not the reason: the camera lens alone does the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
