# Zoom viewfinder with a picture inside, 7 elements, 0.574 to 1.568 times

- lens: US6671461B2/example-23
- source: US6671461B2
- example: Numerical data 23 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 24.652 to 8.841
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 10 aspheric surfaces and shows the scene 0.574 to 1.568 times as
large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.9541 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 24.652 | 8.4479 | 2.3409 | 10.0702 |
| 2 | 15.498 | 5.938 | 8.3613 | 6.5597 |
| 3 | 8.841 | 3.5969 | 16.2888 | 0.9733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -920.9537 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 9.933 | d2 | air | asphere |
| 3 | 9.6882 | 4.151 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -23.0106 | d4 | air | asphere |
| 5 | -14.4812 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 14.7812 | d6 | air | asphere |
| 7 | 11.6881 | 10.4 | 1.52542 / 55.78 | element 4 |
| 8 | -44.1162 | 0.5 | air | asphere |
| 9 | 19.0394 | 21.0918 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.9577 | air |  |
| 11 | infinity | 8.6051 | air | field frame |
| 12 | 18.8914 | 3.0466 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -19.3762 | 2.5 | air |  |
| 14 | -22.1615 | 14 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -13.133 | 16.9541 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2958 | -1.37883E-04 | 3.49813E-06 | -2.85996E-08 |
| 3 | -0.261 | -2.84178E-04 | 2.18425E-06 | 1.89724E-08 |
| 4 | -0.0222 | -3.94404E-05 | 2.36146E-06 | 1.07129E-08 |
| 5 | 0.2136 | 7.49839E-04 | -3.41182E-05 | 9.01815E-07 |
| 6 | -0.0419 | 6.3392E-04 | -3.96052E-05 | 1.13002E-06 |
| 8 | 0.1567 | 1.02994E-04 | 3.46598E-06 | 6.3127E-09 |
| 9 | 0.0129 | -6.13561E-05 | 1.96098E-06 | 0 |
| 12 | 0 | -1.14754E-04 | 2.96268E-06 | -4.33585E-08 |
| 14 | 0 | -1.4435E-04 | -3.21946E-06 | 6.14512E-08 |
| 15 | 0 | -7.32422E-06 | 5.88495E-07 | -9.0915E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.574 |  | 0.0251 | printed | Numerical data 23 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.905 |  | 0.0251 | printed | Numerical data 23 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.568 |  | 0.0251 | printed | Numerical data 23 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.617 | mm | 0.021 | printed | Numerical data 23 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 16.725 | mm | 0.033 | printed | Numerical data 23 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 28.996 | mm | 0.058 | printed | Numerical data 23 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 18.49 | mm | 0.03 | printed | Numerical data 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.569, 0.897, 1.561 in the positions 1 to 3;
  the light reaches the eye with -1.09 to -0.57 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: surface 4 A6:
  printed 2.36146e-08, used 2.36146e-06.
- The table was read by an AI from the text of the patent and traced before it was taken.
