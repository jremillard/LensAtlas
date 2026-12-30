# Zoom viewfinder with a picture inside, 7 elements, 0.873 to 2.418 times

- lens: US6671461B2/example-5
- source: US6671461B2
- example: Numerical data 5 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 24.751 to 8.611
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 7 aspheric surfaces and shows the scene 0.873 to 2.418 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 15.7651 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 24.751 | 29.0804 | 1 | 3.1755 |
| 2 | 16.22 | 15.759 | 8.0891 | 8.1368 |
| 3 | 8.611 | 8.2552 | 22.1773 | 2.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.3543 | 2 | 1.58423 / 30.49 | element 1 |
| 2 | 20.1886 | d2 | air | asphere |
| 3 | 17.8228 | 4.555 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -20.6969 | d4 | air |  |
| 5 | -26.5948 | 0.9712 | 1.58423 / 30.49 | element 3 |
| 6 | 21.3842 | d6 | air | asphere |
| 7 | 49.7469 | 16.0933 | 1.52542 / 55.78 | element 4 |
| 8 | -23.8038 | 0.6446 | air | asphere |
| 9 | 38.3198 | 43.7612 | 1.52542 / 55.78 | element 5 |
| 10 | -63.9202 | 2.7501 | air |  |
| 11 | infinity | 7.1509 | air | field frame |
| 12 | -7.981 | 3.6432 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -11.3215 | 1.2765 | air |  |
| 14 | 16.6904 | 7.6344 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -13.221 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3021 | -3.80325E-05 | 5.97449E-07 | -2.67271E-09 |
| 3 | -0.1774 | -7.61365E-05 | 1.22273E-07 | -3.41547E-10 |
| 6 | -0.0759 | -3.60399E-05 | -1.18573E-07 | 9.28811E-10 |
| 8 | 0.19 | 1.33964E-05 | 5.39206E-08 | -9.03386E-11 |
| 12 | 0 | -2.6923E-04 | -2.03083E-06 | 0 |
| 14 | 0 | 8.14903E-05 | -1.34641E-06 | 0 |
| 15 | 0 | 1.81061E-04 | -6.24901E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.873 |  | 0.0387 | printed | Numerical data 5 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.293 |  | 0.0387 | printed | Numerical data 5 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.418 |  | 0.0387 | printed | Numerical data 5 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 13.11 | mm | 0.026 | printed | Numerical data 5 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 19.409 | mm | 0.039 | printed | Numerical data 5 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 36.29 | mm | 0.073 | printed | Numerical data 5 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.873, 1.293, 2.417 in the positions 1 to 3;
  the light reaches the eye with -0.21 to 1.48 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.46, -0.46, -0.46 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
