# Zoom viewfinder with a picture inside, 7 elements, 0.557 to 2.023 times

- lens: US6671461B2/example-20
- source: US6671461B2
- example: Numerical data 20 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 32.36 to 9.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 5 aspheric surfaces and shows the scene 0.557 to 2.023 times as large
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
| 1 | 32.36 | 11.8115 | 1.0094 | 7.786 |
| 2 | 17.517 | 7.0078 | 6.6799 | 4.6744 |
| 3 | 9.01 | 2.9081 | 14.3532 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.2465 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 8.331 | d2 | air | asphere |
| 3 | 8.3856 | 4.1672 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -17.8798 | d4 | air |  |
| 5 | -13.7008 | 0.7 | 1.58423 / 30.49 | element 3 |
| 6 | 8.6409 | d6 | air | asphere |
| 7 | 11.7739 | 9.8661 | 1.52542 / 55.78 | element 4 |
| 8 | -29.5195 | 1 | air | asphere |
| 9 | 15.0708 | 22.3752 | 1.52542 / 55.78 | element 5 |
| 10 | -416.8001 | 2.041 | air |  |
| 11 | infinity | 2.434 | air | field frame |
| 12 | 15.7244 | 18.3578 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -20.5538 | 1.2739 | air |  |
| 14 | 30.8079 | 3.4263 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -24.2754 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.307 | -5.42129E-05 | 2.66433E-06 | -1.96586E-08 |
| 3 | -0.2445 | -3.33944E-04 | 3.11379E-07 | -1.6475E-08 |
| 6 | -0.065 | -5.31385E-04 | 4.9935E-06 | -6.09994E-08 |
| 8 | 0.1673 | 2.10857E-04 | 1.83918E-07 | 3.12747E-08 |
| 12 | 0 | -1.45924E-03 | 1.59291E-05 | 0 |
| 14 | 0 | 7.0302E-05 | 4.8924E-07 | 0 |
| 15 | 0 | 8.28668E-05 | 3.99233E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.557 |  | 0.0324 | printed | Numerical data 20 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.038 |  | 0.0324 | printed | Numerical data 20 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.023 |  | 0.0324 | printed | Numerical data 20 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 8.356 | mm | 0.017 | printed | Numerical data 20 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.584 | mm | 0.031 | printed | Numerical data 20 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.363 | mm | 0.061 | printed | Numerical data 20 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.555, 1.037, 2.040 in the positions 1 to 3;
  the light reaches the eye with -0.38 to 0.88 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.48, -0.48, -0.49 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Rays traced back from the pupil of the eye meet in the far field within 5 minutes of arc, as the
  eye sees it, up to 0.9 of the half field at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
