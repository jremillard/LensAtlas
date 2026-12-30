# Zoom viewfinder with a picture inside, 7 elements, 0.429 to 1.663 times

- lens: US6671461B2/example-15
- source: US6671461B2
- example: Numerical data 15 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.665 to 8.889
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.429 to 1.663 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.7947 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.665 | 11.2714 | 1.6105 | 7.6649 |
| 2 | 17.724 | 6.9682 | 8.4616 | 5.117 |
| 3 | 8.889 | 3.2721 | 16.2351 | 1.0397 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.4567 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.2589 | d2 | air | asphere |
| 3 | 10.2029 | 4.4631 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -20.4728 | d4 | air | asphere |
| 5 | -9.3096 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3604 | d6 | air | asphere |
| 7 | 16.9815 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -13.8071 | 0.5 | air | asphere |
| 9 | 15.6162 | 22.4902 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.3198 | air |  |
| 11 | infinity | 3.808 | air | field frame |
| 12 | 24.6624 | 15.9445 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -144.7239 | 2.0644 | air |  |
| 14 | 37.1434 | 4.1276 | 1.52542 / 55.78 | element 7 |
| 15 | -14.1033 | 16.7947 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2993 | 5.71536E-05 | -1.74731E-06 | 9.48321E-09 |
| 3 | -0.2562 | -1.82646E-05 | -1.79005E-06 | 5.13165E-09 |
| 4 | -0.02 | 1.472E-04 | -1.56976E-06 | 1.27897E-08 |
| 5 | 0.2127 | 5.4127E-04 | -3.32639E-05 | 5.81147E-07 |
| 6 | -0.0433 | -1.09499E-04 | -2.68424E-05 | 6.74415E-07 |
| 8 | 0.1546 | 2.00697E-04 | -1.61566E-06 | -3.13569E-09 |
| 9 | 0.0164 | 6.95918E-05 | -2.13186E-06 | 0 |
| 12 | 0 | -4.54314E-04 | -3.43968E-06 | 0 |
| 15 | 0 | 4.97954E-05 | 1.10003E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.429 |  | 0.0266 | printed | Numerical data 15 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.813 |  | 0.0266 | printed | Numerical data 15 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.663 |  | 0.0266 | printed | Numerical data 15 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.384 | mm | 0.015 | printed | Numerical data 15 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 13.997 | mm | 0.028 | printed | Numerical data 15 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 28.641 | mm | 0.057 | printed | Numerical data 15 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 17.226 | mm | 0.03 | printed | Numerical data 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.426, 0.807, 1.658 in the positions 1 to 3;
  the light reaches the eye with -1.14 to -0.47 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: thickness of
  surface 1: missing, used 1.0; surface 3 A6: missing, used -1.79005e-06; surface 9 A4: printed
  6.95918e-06, used 6.95918e-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
