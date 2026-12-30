# Zoom viewfinder with a picture inside, 7 elements, 0.53 to 2.054 times

- lens: US6671461B2/example-14
- source: US6671461B2
- example: Numerical data 14 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.791 to 8.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.53 to 2.054 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.8782 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.791 | 12.0419 | 1.1332 | 7.8982 |
| 2 | 17.591 | 7.5075 | 8.3326 | 5.2332 |
| 3 | 8.81 | 3.7196 | 16.3538 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.9717 | 1 | 1.58425 / 30.35 | element 1 |
| 2 | 10.0913 | d2 | air | asphere |
| 3 | 10.3969 | 4.2911 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -21.6082 | d4 | air | asphere |
| 5 | -11.43 | 1 | 1.58425 / 30.35 | element 3 |
| 6 | 9.3984 | d6 | air | asphere |
| 7 | 11.1076 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -24.3057 | 0.5 | air | asphere |
| 9 | 15.7603 | 22.4265 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.2691 | air |  |
| 11 | infinity | 2.55 | air | field frame |
| 12 | 15.9134 | 15.5881 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -39.1 | 1.7582 | air |  |
| 14 | 25.7997 | 5.1865 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -16.7689 | 16.8782 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2943 | -9.84819E-06 | -2.39182E-08 | 4.94427E-10 |
| 3 | -0.2438 | -1.13792E-04 | -6.83279E-08 | -6.63089E-09 |
| 4 | -0.0218 | 6.76356E-05 | -1.1979E-07 | -2.64472E-09 |
| 6 | -0.0422 | -5.28848E-04 | 2.13243E-06 | 1.98353E-08 |
| 8 | 0.1608 | 1.86541E-04 | 1.81579E-07 | 3.74182E-08 |
| 9 | 0.0115 | -3.79724E-05 | -6.23075E-07 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 14 | 0 | 1.76029E-05 | 3.42514E-07 | 0 |
| 15 | 0 | 6.14363E-05 | 4.37825E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.53 |  | 0.0329 | printed | Numerical data 14 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.011 |  | 0.0329 | printed | Numerical data 14 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.054 |  | 0.0329 | printed | Numerical data 14 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.962 | mm | 0.016 | printed | Numerical data 14 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.17 | mm | 0.03 | printed | Numerical data 14 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.83 | mm | 0.062 | printed | Numerical data 14 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.524, 1.000, 2.054 in the positions 1 to 3;
  the light reaches the eye with -1.11 to -0.01 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.30, -1.39 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
