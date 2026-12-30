# Zoom viewfinder with a picture inside, 7 elements, 0.429 to 2.024 times

- lens: US6671461B2/example-16
- source: US6671461B2
- example: Numerical data 16 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.86 to 7.199
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.429 to 2.024 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.8295 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.86 | 10.3532 | 1.25 | 8.8787 |
| 2 | 17.674 | 6.2169 | 7.8558 | 6.4091 |
| 3 | 7.199 | 1.8288 | 17.653 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.6491 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.7182 | d2 | air | asphere |
| 3 | 9.8239 | 4.5281 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -19.658 | d4 | air | asphere |
| 5 | -9.4259 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 9.7259 | d6 | air | asphere |
| 7 | 13.6837 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -17.509 | 0.5 | air | asphere |
| 9 | 15.669 | 22.4657 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.3443 | air |  |
| 11 | infinity | 4.2463 | air | field frame |
| 12 | 24.2774 | 15.9476 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -225.2944 | 2.0463 | air |  |
| 14 | 37.1333 | 3.6458 | 1.52542 / 55.78 | element 7 |
| 15 | -14.1787 | 16.8295 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3022 | 1.94109E-05 | -1.53742E-06 | 9.18621E-09 |
| 3 | -0.2549 | -7.62311E-05 | -2.11044E-06 | 9.22506E-09 |
| 4 | -0.0175 | 1.18065E-04 | -1.28525E-06 | 1.15858E-08 |
| 5 | 0.2594 | 7.73262E-04 | -4.07569E-05 | 6.35774E-07 |
| 6 | -0.0434 | 2.49683E-05 | -3.63701E-05 | 8.31505E-07 |
| 8 | 0.1534 | 1.67581E-04 | -1.3421E-06 | 5.76435E-09 |
| 9 | 0.0177 | 9.17386E-06 | -1.80151E-06 | 0 |
| 12 | 0 | -3.02442E-04 | -2.91068E-06 | 0 |
| 15 | 0 | 5.38216E-05 | 6.59977E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.429 |  | 0.0324 | printed | Numerical data 16 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.809 |  | 0.0324 | printed | Numerical data 16 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.024 |  | 0.0324 | printed | Numerical data 16 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.439 | mm | 0.015 | printed | Numerical data 16 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 14.047 | mm | 0.028 | printed | Numerical data 16 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 35.124 | mm | 0.07 | printed | Numerical data 16 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 17.354 | mm | 0.03 | printed | Numerical data 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.426, 0.805, 2.024 in the positions 1 to 3;
  the light reaches the eye with -1.14 to -0.03 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
