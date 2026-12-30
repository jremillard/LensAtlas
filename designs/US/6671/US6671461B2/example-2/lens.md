# Zoom viewfinder with a picture inside, 7 elements, 0.685 to 2.016 times

- lens: US6671461B2/example-2
- source: US6671461B2
- example: Numerical data 2 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.68 to 8.985
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 7 aspheric surfaces and shows the scene 0.685 to 2.016 times as large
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
| 1 | 26.68 | 11.607 | 1.1067 | 6.3793 |
| 2 | 15.434 | 8.0586 | 7.0086 | 4.0397 |
| 3 | 8.985 | 4.1006 | 13.2454 | 1.6737 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.0457 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 9.232 | d2 | air | asphere |
| 3 | 9.5256 | 4.476 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -22.0049 | d4 | air |  |
| 5 | -10.2911 | 0.7 | 1.58423 / 30.49 | element 3 |
| 6 | 9.8912 | d6 | air | asphere |
| 7 | 36.5176 | 3.5263 | 1.52542 / 55.78 | element 4 |
| 8 | -11.257 | 0.5 | air | asphere |
| 9 | 17.5358 | 29.0967 | 1.52542 / 55.78 | element 5 |
| 10 | -218.6484 | 2.7527 | air |  |
| 11 | infinity | 2.9177 | air | field frame |
| 12 | 19.1732 | 17.0445 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -20.5269 | 1.4765 | air |  |
| 14 | 39.9369 | 3.4455 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -20.1555 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3017 | 4.40512E-05 | 1.04845E-06 | -4.86973E-09 |
| 3 | -0.1847 | -1.74316E-04 | -2.38197E-07 | -6.24988E-09 |
| 6 | -0.0683 | -4.82178E-04 | 3.96724E-06 | -3.64804E-08 |
| 8 | 0.1808 | 9.81681E-05 | 8.46115E-07 | 8.50642E-09 |
| 12 | 0 | -5.68528E-04 | -1.76882E-07 | 0 |
| 14 | 0 | -5.49243E-05 | 1.22082E-06 | 0 |
| 15 | 0 | -2.37429E-05 | 1.03731E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.685 |  | 0.0323 | printed | Numerical data 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.176 |  | 0.0323 | printed | Numerical data 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.016 |  | 0.0323 | printed | Numerical data 2 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.29 | mm | 0.021 | printed | Numerical data 2 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 17.649 | mm | 0.035 | printed | Numerical data 2 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.256 | mm | 0.061 | printed | Numerical data 2 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.011 | mm | 0.03 | printed | Numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.684, 1.176, 2.030 in the positions 1 to 3;
  the light reaches the eye with -0.32 to 0.89 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.48, -0.48, -0.47 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: surface 3 K:
  printed -0.847, used -0.1847.
- The table was read by an AI from the text of the patent and traced before it was taken.
