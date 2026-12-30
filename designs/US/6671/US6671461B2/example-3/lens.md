# Zoom viewfinder with a picture inside, 7 elements, 0.692 to 2.018 times

- lens: US6671461B2/example-3
- source: US6671461B2
- example: Numerical data 3 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.656 to 8.976
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 7 aspheric surfaces and shows the scene 0.692 to 2.018 times as large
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
| 1 | 26.656 | 25.7084 | 1 | 2.8644 |
| 2 | 15.374 | 12.8854 | 9.0863 | 5.0585 |
| 3 | 8.976 | 7.7602 | 19.865 | 1.4948 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.0118 | 1.6264 | 1.58423 / 30.49 | element 1 |
| 2 | 15.0266 | d2 | air | asphere |
| 3 | 13.6624 | 4.2776 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -19.735 | d4 | air |  |
| 5 | -23.9768 | 0.68 | 1.58423 / 30.49 | element 3 |
| 6 | 15.4052 | d6 | air | asphere |
| 7 | 64.0979 | 14.4273 | 1.52542 / 55.78 | element 4 |
| 8 | -16.0524 | 0.5 | air | asphere |
| 9 | 46.4363 | 39.5267 | 1.52542 / 55.78 | element 5 |
| 10 | -21.012 | 3.7943 | air |  |
| 11 | infinity | 6.9095 | air | field frame |
| 12 | -9.9877 | 3.6912 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -15.7572 | 0.9421 | air |  |
| 14 | 19.1293 | 7.8836 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -10.9574 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3019 | -1.08535E-04 | 1.48477E-06 | -7.3706E-09 |
| 3 | -0.1784 | -1.38562E-04 | 1.91486E-07 | -9.59282E-10 |
| 6 | -0.076 | -4.7045E-05 | -2.115E-06 | 3.61544E-08 |
| 8 | 0.193 | 4.06798E-05 | -8.51164E-08 | 3.41981E-09 |
| 12 | 0 | -4.97284E-04 | -5.19125E-06 | 0 |
| 14 | 0 | 1.11128E-04 | -2.84749E-06 | 0 |
| 15 | 0 | 1.70029E-04 | -6.56818E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.692 |  | 0.0323 | printed | Numerical data 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.181 |  | 0.0323 | printed | Numerical data 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.018 |  | 0.0323 | printed | Numerical data 3 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.375 | mm | 0.021 | printed | Numerical data 3 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 17.709 | mm | 0.035 | printed | Numerical data 3 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.248 | mm | 0.06 | printed | Numerical data 3 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 14.99 | mm | 0.03 | printed | Numerical data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.692, 1.181, 2.017 in the positions 1 to 3;
  the light reaches the eye with -0.31 to 0.90 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.47, -0.46, -0.44 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
