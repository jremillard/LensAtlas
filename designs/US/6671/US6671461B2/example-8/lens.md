# Zoom viewfinder with a picture inside, 8 elements, 0.743 to 2.076 times

- lens: US6671461B2/example-8
- source: US6671461B2
- example: Numerical data 8 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 23.954 to 8.727
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 8 elements and 9 aspheric surfaces and shows the scene 0.743 to 2.076 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 17.0491 behind surface 16, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 23.954 | 9.1388 | 4.9642 | 6.6307 |
| 2 | 17.549 | 7.1293 | 8.4021 | 5.201 |
| 3 | 8.727 | 3.3607 | 16.3723 | 0.9994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.9203 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.085 | d2 | air | asphere |
| 3 | 10.2485 | 4.2776 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -21.9093 | d4 | air | asphere |
| 5 | -10.0501 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3501 | d6 | air | asphere |
| 7 | 11.5799 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -21.8697 | 0.5 | air | asphere |
| 9 | 15.836 | 22.6385 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.1715 | air |  |
| 11 | infinity | 2.55 | air | field frame |
| 12 | 18.8734 | 15.56 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -20.0934 | 1.75 | air |  |
| 14 | 36.0448 | 5.3393 | 1.52542 / 55.78 | element 7 |
| 15 | -13.2074 | 1 | 1.58423 / 30.49 | element 8 |
| 16 | -18.5585 | 17.0491 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.295 | -2.88906E-05 | 1.8191E-07 | -1.52765E-09 |
| 3 | -0.2463 | -1.12182E-04 | -6.22353E-07 | 2.82153E-09 |
| 4 | -0.0226 | 8.40588E-05 | -7.72274E-07 | 6.21797E-09 |
| 5 | 0.2122 | 1.04005E-03 | -6.22976E-05 | 1.48889E-06 |
| 6 | -0.0428 | 4.2051E-04 | -5.35363E-05 | 1.24406E-06 |
| 8 | 0.1561 | 2.7862E-04 | -1.75114E-06 | 1.84964E-08 |
| 9 | 0.0138 | 7.75842E-05 | -2.54066E-06 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 16 | 0 | 1.54561E-05 | 6.06156E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.743 |  | 0.0332 | printed | Numerical data 8 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.02 |  | 0.0332 | printed | Numerical data 8 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.076 |  | 0.0332 | printed | Numerical data 8 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 11.16 | mm | 0.022 | printed | Numerical data 8 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.304 | mm | 0.031 | printed | Numerical data 8 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 31.158 | mm | 0.062 | printed | Numerical data 8 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.735, 1.009, 2.076 in the positions 1 to 3;
  the light reaches the eye with -1.05 to 0.03 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.23, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
