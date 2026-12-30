# Zoom viewfinder with a picture inside, 7 elements, 0.533 to 2.05 times

- lens: US6671461B2/example-13
- source: US6671461B2
- example: Numerical data 13 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.897 to 8.803
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.533 to 2.05 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.6524 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.897 | 11.754 | 1.25 | 7.6424 |
| 2 | 17.661 | 7.4253 | 8.1247 | 5.0964 |
| 3 | 8.803 | 3.7541 | 15.8923 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.7316 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.3218 | d2 | air | asphere |
| 3 | 10.2841 | 4.3636 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -19.9166 | d4 | air | asphere |
| 5 | -9.8214 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.1214 | d6 | air | asphere |
| 7 | 13.2873 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -17.5762 | 0.5 | air | asphere |
| 9 | 15.4406 | 22.6932 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.1168 | air |  |
| 11 | infinity | 2.4325 | air | field frame |
| 12 | 28.5591 | 14.7924 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -24.5754 | 1.262 | air |  |
| 14 | 27.5003 | 4.1395 | 1.52542 / 55.78 | element 7 |
| 15 | -16.2956 | 16.6524 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2951 | -9.8547E-06 | -3.31289E-07 | 3.0006E-09 |
| 3 | -0.2607 | -9.27092E-05 | -8.01222E-07 | 2.80942E-09 |
| 4 | -0.0224 | 1.023E-04 | -7.73167E-07 | 5.82839E-09 |
| 5 | 0.2137 | 5.86855E-04 | -2.95943E-05 | 6.45936E-07 |
| 6 | -0.0425 | -2.30372E-05 | -2.55725E-05 | 6.22366E-07 |
| 8 | 0.1564 | 1.56106E-04 | -7.63871E-08 | 4.09536E-09 |
| 9 | 0.0137 | 9.52536E-07 | -1.05084E-06 | 0 |
| 12 | 0 | -1.2345E-03 | 1E-05 | 0 |
| 15 | 0 | 3.90391E-05 | 1.54761E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.533 |  | 0.0328 | printed | Numerical data 13 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.007 |  | 0.0328 | printed | Numerical data 13 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.05 |  | 0.0328 | printed | Numerical data 13 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.468 | mm | 0.015 | printed | Numerical data 13 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 14.111 | mm | 0.028 | printed | Numerical data 13 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 28.722 | mm | 0.057 | printed | Numerical data 13 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 14.01 | mm | 0.03 | printed | Numerical data 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.528, 1.000, 2.050 in the positions 1 to 3;
  the light reaches the eye with -1.11 to 0.01 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.37 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
