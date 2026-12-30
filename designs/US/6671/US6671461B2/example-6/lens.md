# Zoom viewfinder with a picture inside, 7 elements, 0.743 to 2.072 times

- lens: US6671461B2/example-6
- source: US6671461B2
- example: Numerical data 6 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 23.854 to 8.739
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.743 to 2.072 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 17.0491 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 23.854 | 9.1623 | 4.9049 | 6.619 |
| 2 | 17.511 | 7.1846 | 8.2975 | 5.2041 |
| 3 | 8.739 | 3.4243 | 16.2619 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.9112 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.0742 | d2 | air | asphere |
| 3 | 10.3535 | 4.3238 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -20.9984 | d4 | air | asphere |
| 5 | -10.0333 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3333 | d6 | air | asphere |
| 7 | 11.313 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -23.1581 | 0.5 | air | asphere |
| 9 | 15.7417 | 22.5485 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.2615 | air |  |
| 11 | infinity | 2.55 | air | field frame |
| 12 | 15.231 | 15.56 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -39.13 | 1.75 | air |  |
| 14 | 24.5529 | 5.32 | 1.497 / 81.54 | element 7 |
| 15 | -15.8669 | 17.0491 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.295 | 5.82582E-06 | -2.91852E-07 | 1.53866E-09 |
| 3 | -0.2618 | -8.99427E-05 | -3.14079E-07 | -8.23133E-09 |
| 4 | -0.0224 | 8.74333E-05 | -3.77249E-07 | -3.31925E-09 |
| 5 | 0.2138 | 6.11164E-04 | -3.28266E-05 | 7.55363E-07 |
| 6 | -0.0425 | 2.44411E-05 | -2.80434E-05 | 6.7088E-07 |
| 8 | 0.1564 | 2.36396E-04 | -1.54507E-06 | 3.28513E-08 |
| 9 | 0.0138 | 7.48388E-06 | -1.90449E-06 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 15 | 0 | 5.20019E-05 | 1.50643E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.743 |  | 0.0332 | printed | Numerical data 6 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.016 |  | 0.0332 | printed | Numerical data 6 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.072 |  | 0.0332 | printed | Numerical data 6 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 11.156 | mm | 0.022 | printed | Numerical data 6 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.252 | mm | 0.031 | printed | Numerical data 6 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 31.104 | mm | 0.062 | printed | Numerical data 6 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.734, 1.005, 2.073 in the positions 1 to 3;
  the light reaches the eye with -1.04 to 0.04 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.22, -1.28, -1.37 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: surface 5 A6:
  printed -328266, used -3.28266e-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
