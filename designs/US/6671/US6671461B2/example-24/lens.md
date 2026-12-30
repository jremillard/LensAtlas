# Zoom viewfinder with a picture inside, 7 elements, 0.457 to 1.602 times

- lens: US6671461B2/example-24
- source: US6671461B2
- example: Numerical data 24 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 30.208 to 8.701
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 10 aspheric surfaces and shows the scene 0.457 to 1.602 times as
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
| 1 | 30.208 | 11.4348 | 1.25 | 8.1779 |
| 2 | 17.858 | 8.0329 | 6.8862 | 5.9436 |
| 3 | 8.701 | 4.3575 | 14.8224 | 1.6828 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.2465 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 8.8816 | d2 | air | asphere |
| 3 | 10.2728 | 4.1473 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -18.0037 | d4 | air | asphere |
| 5 | -10.0864 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3864 | d6 | air | asphere |
| 7 | 19.6921 | 4.3014 | 1.52542 / 55.78 | element 4 |
| 8 | -13.1461 | 0.5 | air | asphere |
| 9 | 21.4624 | 27.5577 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.133 | air |  |
| 11 | infinity | 8.3794 | air | field frame |
| 12 | 18.8914 | 3.1249 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -18.8429 | 2.5 | air |  |
| 14 | -19.8984 | 14 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -12.6982 | 16.9541 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2958 | 3.44925E-06 | 4.20426E-07 | -7.66223E-09 |
| 3 | -0.2616 | -2.70426E-04 | 1.77644E-06 | -2.00847E-07 |
| 4 | -0.0223 | -7.38297E-05 | 6.70806E-07 | -1.54652E-07 |
| 5 | 0.2135 | 3.49998E-04 | -1.71207E-05 | 3.68862E-07 |
| 6 | -0.043 | -1.78394E-04 | -7.98576E-06 | 1.76981E-07 |
| 8 | 0.1579 | 4.99038E-06 | 8.82927E-07 | 1.18585E-08 |
| 9 | 0.012 | -1.2873E-04 | 5.21275E-07 | 0 |
| 12 | 0 | -2.49634E-04 | 1.72455E-07 | 2.31794E-09 |
| 14 | 0 | 8.06332E-06 | 4.07603E-07 | -1.41628E-08 |
| 15 | 0 | 3.96776E-05 | 5.11111E-08 | -1.38979E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.457 |  | 0.0256 | printed | Numerical data 24 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.775 |  | 0.0256 | printed | Numerical data 24 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.602 |  | 0.0256 | printed | Numerical data 24 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 8.505 | mm | 0.017 | printed | Numerical data 24 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 14.412 | mm | 0.029 | printed | Numerical data 24 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 29.797 | mm | 0.06 | printed | Numerical data 24 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 18.603 | mm | 0.03 | printed | Numerical data 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.453, 0.768, 1.595 in the positions 1 to 3;
  the light reaches the eye with -1.13 to -0.54 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: radius of
  surface 13: missing, used -18.8429; surface 4 A4: missing, used -7.38297e-05; surface 8 A6:
  printed 8.8293e-07, used 8.82927e-07.
- The table was read by an AI from the text of the patent and traced before it was taken.
