# Zoom viewfinder with a picture inside, 7 elements, 0.394 to 1.049 times

- lens: US6671461B2/example-21
- source: US6671461B2
- example: Numerical data 21 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 32.118 to 12.091
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.394 to 1.049 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 13.5 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 32.118 | 8.2666 | 0.8 | 5.3399 |
| 2 | 19.007 | 5.9354 | 5.622 | 2.8492 |
| 3 | 12.091 | 3.4477 | 10.2589 | 0.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.3919 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.3748 | d2 | air | asphere |
| 3 | 14.1522 | 3.7 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -9.266 | d4 | air | asphere |
| 5 | -7.5095 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 13.7636 | d6 | air |  |
| 7 | 20.387 | 10 | 1.52542 / 55.78 | element 4 |
| 8 | -13.4385 | 0.4 | air | asphere |
| 9 | 12.4702 | 22 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 7.9991 | air | field frame |
| 12 | 18.8914 | 3.1688 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -15.1681 | 2 | air |  |
| 14 | -13.4956 | 12.2 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -10.7971 | 13.5 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.8801 | 8.93195E-05 | -1.59803E-05 | 2.26734E-07 | 0 |
| 3 | -26.0761 | 8.01991E-04 | -1.09865E-04 | 4.19307E-06 | -1.65929E-07 |
| 4 | 0.7079 | 1.9015E-04 | -3.87917E-05 | 8.76025E-07 | -3.24756E-08 |
| 5 | -0.4742 | 4.50016E-04 | 4.48738E-05 | -3.79556E-06 | 0 |
| 8 | 0.814 | -1.1243E-03 | 5.37408E-05 | -1.01121E-06 | 0 |
| 9 | -2.4434 | -1.05938E-03 | 4.60167E-05 | -8.38383E-07 | 0 |
| 12 | 0 | 4.97477E-04 | -3.14535E-05 | -3.04078E-08 | 0 |
| 14 | 0 | -8.27827E-04 | 5.41341E-05 | -6.06561E-07 | 0 |
| 15 | 0 | -4.89807E-06 | 7.07749E-06 | -9.70475E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.394 |  | 0.0168 | printed | Numerical data 21 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.659 |  | 0.0168 | printed | Numerical data 21 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.049 |  | 0.0168 | printed | Numerical data 21 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 6.866 | mm | 0.014 | printed | Numerical data 21 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 11.492 | mm | 0.023 | printed | Numerical data 21 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 18.288 | mm | 0.037 | printed | Numerical data 21 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 17.434 | mm | 0.03 | printed | Numerical data 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.393, 0.659, 1.049 in the positions 1 to 3;
  the light reaches the eye with -0.35 to -0.12 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.41, -0.44, -0.49 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: radius of
  surface 2: printed 10.37488, used 10.3748.
- The table was read by an AI from the text of the patent and traced before it was taken.
