# Zoom viewfinder with a picture inside, 7 elements, 0.743 to 2.07 times

- lens: US6671461B2/example-7
- source: US6671461B2
- example: Numerical data 7 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 23.875 to 8.746
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.743 to 2.07 times as large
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
| 1 | 23.875 | 9.1683 | 4.8993 | 6.6171 |
| 2 | 17.526 | 7.1925 | 8.2891 | 5.2031 |
| 3 | 8.746 | 3.4339 | 16.2507 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.9602 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.0611 | d2 | air | asphere |
| 3 | 10.3753 | 4.3253 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -20.8601 | d4 | air | asphere |
| 5 | -10.0315 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3315 | d6 | air | asphere |
| 7 | 11.2984 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -23.0708 | 0.5 | air | asphere |
| 9 | 15.8095 | 22.553 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.257 | air |  |
| 11 | infinity | 2.55 | air | field frame |
| 12 | 15.4188 | 15.56 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -37.3902 | 1.75 | air |  |
| 14 | 20.4078 | 5.32 | 1.43389 / 95.15 | element 7 |
| 15 | -14.4726 | 17.0491 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.2949 | 6.66017E-06 | -2.62591E-07 | 1.12121E-09 |
| 3 | -0.2625 | -7.9719E-05 | -6.29748E-07 | -1.17464E-09 |
| 4 | -0.0226 | 9.61346E-05 | -6.24988E-07 | -2.63996E-09 |
| 5 | 0.2132 | 6.22361E-04 | -3.35122E-05 | 7.43683E-07 |
| 6 | -0.0427 | 3.84712E-05 | -2.913E-05 | 6.92795E-07 |
| 8 | 0.1561 | 2.24263E-04 | -1.03011E-06 | 3.32247E-08 |
| 9 | 0.0135 | -5.19982E-06 | -1.46612E-06 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 15 | 0 | 7.35154E-05 | 2.26014E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.743 |  | 0.0331 | printed | Numerical data 7 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.015 |  | 0.0331 | printed | Numerical data 7 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.07 |  | 0.0331 | printed | Numerical data 7 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 11.146 | mm | 0.022 | printed | Numerical data 7 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.237 | mm | 0.03 | printed | Numerical data 7 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 31.075 | mm | 0.062 | printed | Numerical data 7 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.734, 1.004, 2.071 in the positions 1 to 3;
  the light reaches the eye with -1.05 to 0.02 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.23, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
