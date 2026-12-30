# Zoom viewfinder with a picture inside, 7 elements, 0.528 to 2.073 times

- lens: US6671461B2/example-19
- source: US6671461B2
- example: Numerical data 19 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.663 to 8.778
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.528 to 2.073 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.9055 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.663 | 11.7539 | 1.25 | 8.1857 |
| 2 | 17.287 | 7.0573 | 8.5614 | 5.3729 |
| 3 | 8.778 | 3.4654 | 16.1337 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8071 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 8.9754 | d2 | air | asphere |
| 3 | 9.9087 | 4.3628 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -23.7155 | d4 | air | asphere |
| 5 | -10.0428 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3428 | d6 | air | asphere |
| 7 | 11.5157 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -22.7435 | 0.5 | air | asphere |
| 9 | 15.437 | 22.2718 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.1155 | air |  |
| 11 | infinity | 2.3895 | air | field frame |
| 12 | 18.2155 | 15.5672 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -36.4337 | 1.8054 | air |  |
| 14 | 26.166 | 4.9762 | 1.52542 / 55.78 | element 7 |
| 15 | -16.4971 | 16.9055 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2947 | 2.38204E-05 | 4.876E-07 | -3.73584E-09 |
| 3 | -0.262 | -1.35699E-04 | 4.65011E-07 | -1.87327E-08 |
| 4 | -0.0225 | 4.04582E-05 | 7.12976E-08 | -9.7645E-09 |
| 5 | 0.2139 | 6.19005E-04 | -3.14679E-05 | 7.58697E-07 |
| 6 | -0.0424 | 4.58626E-05 | -2.40512E-05 | 5.34729E-07 |
| 8 | 0.1566 | 2.05649E-04 | 2.93949E-07 | 2.68796E-08 |
| 9 | 0.0143 | 7.12313E-06 | -6.74794E-07 | 0 |
| 12 | 0 | -1.15138E-03 | 8.42829E-06 | 0 |
| 15 | 0 | 4.5611E-05 | 1.18793E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.528 |  | 0.0332 | printed | Numerical data 19 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.033 |  | 0.0332 | printed | Numerical data 19 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.073 |  | 0.0332 | printed | Numerical data 19 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.927 | mm | 0.016 | printed | Numerical data 19 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.503 | mm | 0.031 | printed | Numerical data 19 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 31.114 | mm | 0.062 | printed | Numerical data 19 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.009 | mm | 0.03 | printed | Numerical data 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.522, 1.023, 2.074 in the positions 1 to 3;
  the light reaches the eye with -1.11 to 0.03 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: thickness of
  surface 5: missing, used 1.0; surface 6 A6: printed -2.40512e-06, used -2.40512e-05; surface 9 A6:
  missing, used -6.74794e-07.
- The table was read by an AI from the text of the patent and traced before it was taken.
