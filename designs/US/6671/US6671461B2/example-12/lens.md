# Zoom viewfinder with a picture inside, 7 elements, 0.53 to 2.05 times

- lens: US6671461B2/example-12
- source: US6671461B2
- example: Numerical data 12 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.694 to 8.796
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.53 to 2.05 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.822 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.694 | 11.4582 | 1.2808 | 8.0121 |
| 2 | 17.618 | 6.8773 | 8.5674 | 5.3064 |
| 3 | 8.796 | 3.0038 | 16.7674 | 0.9799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.6894 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 9.9227 | d2 | air | asphere |
| 3 | 10.2741 | 4.2589 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -23.8681 | d4 | air | asphere |
| 5 | -10.348 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.648 | d6 | air | asphere |
| 7 | 11.1372 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -26.1339 | 0.5 | air | asphere |
| 9 | 15.5869 | 22.3572 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.4528 | air |  |
| 11 | infinity | 3.0665 | air | field frame |
| 12 | 15.8132 | 15.9408 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -75.757 | 2.0915 | air |  |
| 14 | 27.2996 | 4.8098 | 1.52542 / 55.78 | element 7 |
| 15 | -16.0615 | 16.822 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2951 | 2.66909E-05 | -2.25605E-07 | 9.99104E-11 |
| 3 | -0.2614 | -8.86459E-05 | -2.02523E-07 | -5.25729E-09 |
| 4 | -0.0224 | 6.51575E-05 | -1.53327E-07 | -1.18392E-09 |
| 5 | 0.2138 | 4.33241E-04 | -1.93785E-05 | 4.02985E-07 |
| 6 | -0.0427 | -9.91769E-05 | -1.51811E-05 | 3.40669E-07 |
| 8 | 0.1565 | 2.28575E-04 | -1.22359E-07 | 3.27751E-08 |
| 9 | 0.014 | 4.56644E-06 | -9.81069E-07 | 0 |
| 12 | 0 | -7.24335E-04 | 3.64409E-06 | 0 |
| 15 | 0 | 4.99493E-05 | 9.74998E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.53 |  | 0.0328 | printed | Numerical data 12 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.007 |  | 0.0328 | printed | Numerical data 12 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.05 |  | 0.0328 | printed | Numerical data 12 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 8.482 | mm | 0.017 | printed | Numerical data 12 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 16.1 | mm | 0.032 | printed | Numerical data 12 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 32.782 | mm | 0.066 | printed | Numerical data 12 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.991 | mm | 0.03 | printed | Numerical data 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.524, 0.997, 2.050 in the positions 1 to 3;
  the light reaches the eye with -1.11 to -0.00 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
