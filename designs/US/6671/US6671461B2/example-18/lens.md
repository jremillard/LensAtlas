# Zoom viewfinder with a picture inside, 7 elements, 0.435 to 1.691 times

- lens: US6671461B2/example-18
- source: US6671461B2
- example: Numerical data 18 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.426 to 8.847
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.435 to 1.691 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 22.5403 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.426 | 11.1798 | 1.7379 | 7.6797 |
| 2 | 17.596 | 6.8982 | 8.5495 | 5.1496 |
| 3 | 8.847 | 3.2011 | 16.3243 | 1.0719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.5495 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 10.1706 | d2 | air | asphere |
| 3 | 10.3729 | 4.4126 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -19.6559 | d4 | air | asphere |
| 5 | -9.5997 | 1 | 1.58425 / 30.35 | element 3, asphere |
| 6 | 9.8997 | d6 | air | asphere |
| 7 | 14.3933 | 9.9 | 1.52542 / 55.78 | element 4 |
| 8 | -15.6309 | 0.5 | air | asphere |
| 9 | 15.7116 | 22.494 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 2.316 | air |  |
| 11 | infinity | 3.6826 | air | field frame |
| 12 | 27.7932 | 16.0681 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -173.7673 | 2.3552 | air |  |
| 14 | 35.5235 | 4.0389 | 1.52542 / 55.78 | element 7 |
| 15 | -14.3073 | 22.5403 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3005 | 6.14835E-05 | -1.68311E-06 | 8.77195E-09 |
| 3 | -0.2546 | -2.04009E-06 | -1.97626E-06 | 8.97003E-09 |
| 4 | -0.0188 | 1.56534E-04 | -1.56324E-06 | 1.26722E-08 |
| 5 | 0.2126 | 4.66912E-04 | -3.8624E-05 | 1.14314E-06 |
| 6 | -0.0436 | -2.20422E-04 | -2.72889E-05 | 8.4383E-07 |
| 8 | 0.1534 | 2.24324E-04 | -3.90532E-06 | 2.12435E-08 |
| 9 | 0.0178 | 4.5062E-05 | -3.09867E-06 | 0 |
| 12 | 0 | -7.56343E-04 | 8.42941E-07 | 0 |
| 15 | 0 | 3.82666E-05 | 2.37037E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.435 |  | 0.0271 | printed | Numerical data 18 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.824 |  | 0.0271 | printed | Numerical data 18 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.691 |  | 0.0271 | printed | Numerical data 18 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 7.656 | mm | 0.015 | printed | Numerical data 18 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 14.498 | mm | 0.029 | printed | Numerical data 18 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 29.743 | mm | 0.059 | printed | Numerical data 18 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 17.593 | mm | 0.03 | printed | Numerical data 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.430, 0.815, 1.682 in the positions 1 to 3;
  the light reaches the eye with -1.14 to -0.45 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.20, -1.29, -1.38 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- Numbers that are missing or misprinted in this patent, but agree in the other two: Abbe number of
  surface 3: missing, used 55.78.
- The table was read by an AI from the text of the patent and traced before it was taken.
