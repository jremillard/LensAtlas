# Zoom viewfinder with a picture inside, 7 elements, 0.427 to 2.149 times

- lens: US6671461B2/example-17
- source: US6671461B2
- example: Numerical data 17 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 34.1 to 6.723
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.427 to 2.149 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.8589 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 34.1 | 10.0156 | 1.25 | 9.1244 |
| 2 | 17.683 | 5.987 | 7.6739 | 6.7292 |
| 3 | 6.723 | 1.4776 | 17.9124 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -713.7698 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 11.0797 | d2 | air | asphere |
| 3 | 9.7135 | 4.62 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -18.4096 | d4 | air | asphere |
| 5 | -9.1335 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 9.4327 | d6 | air | asphere |
| 7 | 13.0353 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -18.2574 | 0.5 | air | asphere |
| 9 | 15.8017 | 22.4291 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.3809 | air |  |
| 11 | infinity | 4.1914 | air | field frame |
| 12 | 23.7178 | 15.9419 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -188.7242 | 2.0225 | air |  |
| 14 | 38.0414 | 3.6351 | 1.52542 / 55.78 | element 7 |
| 15 | -14.0922 | 16.8589 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3025 | -3.21798E-05 | -7.78889E-07 | 5.08606E-09 |
| 3 | -0.2547 | -1.33313E-04 | -1.48099E-06 | 7.55992E-09 |
| 4 | -0.0172 | 1.11743E-04 | -9.24392E-07 | 9.33552E-09 |
| 5 | 0.2714 | 1.27697E-03 | -8.18736E-05 | 1.94631E-06 |
| 6 | -0.0432 | 3.65213E-04 | -6.62961E-05 | 1.63076E-06 |
| 8 | 0.1534 | 1.31305E-04 | -7.77237E-07 | 1.72405E-08 |
| 9 | 0.0176 | -4.3411E-05 | -9.40302E-07 | 0 |
| 12 | 0 | -2.47396E-04 | -3.97394E-06 | 0 |
| 15 | 0 | 5.72418E-05 | 3.57168E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.427 |  | 0.0344 | printed | Numerical data 17 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.806 |  | 0.0344 | printed | Numerical data 17 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.149 |  | 0.0344 | printed | Numerical data 17 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.358 | mm | 0.015 | printed | Numerical data 17 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 13.901 | mm | 0.028 | printed | Numerical data 17 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 37.053 | mm | 0.074 | printed | Numerical data 17 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 17.239 | mm | 0.03 | printed | Numerical data 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.424, 0.801, 2.151 in the positions 1 to 3;
  the light reaches the eye with -1.13 to 0.15 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.19, -1.28, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: radius of
  surface 4: missing, used -18.4096.
- The table was read by an AI from the text of the patent and traced before it was taken.
