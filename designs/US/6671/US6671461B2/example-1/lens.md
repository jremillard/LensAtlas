# Zoom viewfinder with a picture inside, 7 elements, 0.536 to 2.075 times

- lens: US6671461B2/example-1
- source: US6671461B2
- example: Numerical data 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.541 to 8.746
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.536 to 2.075 times as large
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
| 1 | 33.541 | 11.6242 | 1.25 | 7.8209 |
| 2 | 17.525 | 7.1879 | 8.2976 | 5.2097 |
| 3 | 8.746 | 3.4246 | 16.2705 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.6172 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.0913 | d2 | air | asphere |
| 3 | 10.3392 | 4.3149 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -21.0217 | d4 | air | asphere |
| 5 | -10.0239 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 10.3239 | d6 | air | asphere |
| 7 | 11.2869 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -23.2085 | 0.5 | air | asphere |
| 9 | 15.7633 | 22.5495 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.2605 | air |  |
| 11 | infinity | 2.55 | air | field frame |
| 12 | 15.9503 | 15.56 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -38.889 | 1.75 | air |  |
| 14 | 25.2612 | 5.32 | 1.52542 / 55.78 | element 7 |
| 15 | -16.9795 | 17.0491 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.295 | 2.10279E-06 | -2.71836E-07 | 1.45499E-09 |
| 3 | -0.261 | -9.12395E-05 | -3.93632E-07 | -6.31136E-09 |
| 4 | -0.0224 | 8.97235E-05 | -4.73271E-07 | -1.3781E-09 |
| 5 | 0.2143 | 6.18253E-04 | -3.45137E-05 | 7.99836E-07 |
| 6 | -0.0423 | 1.66996E-06 | -2.6086E-05 | 6.01778E-07 |
| 8 | 0.1568 | 2.2242E-04 | -1.28141E-06 | 3.95727E-08 |
| 9 | 0.014 | -1.1194E-05 | -1.42736E-06 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 15 | 0 | 4.29178E-05 | 1.34232E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.536 |  | 0.0332 | printed | Numerical data 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.016 |  | 0.0332 | printed | Numerical data 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.075 |  | 0.0332 | printed | Numerical data 1 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 8.047 | mm | 0.016 | printed | Numerical data 1 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.253 | mm | 0.031 | printed | Numerical data 1 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 31.147 | mm | 0.062 | printed | Numerical data 1 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.009 | mm | 0.03 | printed | Numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.530, 1.006, 2.076 in the positions 1 to 3;
  the light reaches the eye with -1.11 to 0.03 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: radius of
  surface 7: printed 11.289, used 11.2869.
- The table was read by an AI from the text of the patent and traced before it was taken.
