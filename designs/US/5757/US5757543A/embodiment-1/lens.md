# Zoom viewfinder, 0.4 to 1 times

- lens: US5757543A/embodiment-1
- source: US5757543A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co. Ltd. from the patent "Keplerian variable magnification
finder". It has 5 elements and 5 aspheric surfaces and shows the scene 0.4 to 1 times as large as
the bare eye sees it.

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
- Half field: 25.2 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.2 | 8.433 | 3.576 | 14.93 |
| 2 | 15.4 | 0.665 | 6.312 | 19.962 |
| 3 | 9.5 | 0.918 | 0.8 | 25.222 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.51 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 11.763 | d2 | air |  |
| 3 | 7.141 | 2.7 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 10.084 | d4 | air | asphere |
| 5 | 14.833 | 3 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.448 | d6 | air | asphere |
| 7 | 11.083 | 29.5 | 1.5254 / 56.25 | element 4 |
| 8 | infinity | 1 | air |  |
| 9 | 17.558 | 2.3 | 1.49241 / 57.66 | element 5 |
| 10 | -24.07 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.1047E-05 | -3.7323E-05 | -4.3583E-07 | -1.6258E-08 |
| 4 | -0.171 | 2.5258E-04 | -5.7016E-05 | 1.0263E-07 | 1.0868E-07 |
| 5 | 0.0922 | -7.5195E-04 | 8.4373E-06 | -3.2078E-06 | 3.5716E-07 |
| 6 | 0.1207 | -2.2063E-04 | 3.0166E-06 | -7.709E-07 | 1.2903E-07 |
| 10 | 0.1216 | 1.0526E-04 | -3.1631E-06 | 1.1965E-07 | -1.772E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.63 |  | 0.0063 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1 |  | 0.01 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.400, 0.633, 1.000 in the positions 1 to 3;
  the light reaches the eye with 0.00 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The patent prints d7 = 43.50 and d6 = 0.930, 5.962, 11.222. The printed focal lengths of the
  objective are right, but its picture then lies 14.00 mm in front of the place where the eyepiece
  needs it, at all three positions, and the magnifications come out as 0.24 to 0.60. With 14.00 mm
  moved from the prism to the air in front of it (the path along the two roof mirrors), d7 is 29.50
  as in embodiments 2 and 4, and all magnifications follow. Read so.
- The table was read by an AI from the text of the patent and traced before it was taken.
