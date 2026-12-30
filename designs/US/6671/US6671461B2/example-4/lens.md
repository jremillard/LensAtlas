# Zoom viewfinder with a picture inside, 7 elements, 0.574 to 1.68 times

- lens: US6671461B2/example-4
- source: US6671461B2
- example: Numerical data 4 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.946 to 9.003
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 7 aspheric surfaces and shows the scene 0.574 to 1.68 times as large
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
| 1 | 26.946 | 21.4497 | 1 | 1.9906 |
| 2 | 15.541 | 10.4751 | 7.7777 | 3.8269 |
| 3 | 9.003 | 6.4304 | 16.8353 | 1.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.7265 | 0.7033 | 1.58423 / 30.49 | element 1 |
| 2 | 12.5528 | d2 | air | asphere |
| 3 | 11.361 | 3.8444 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -15.8341 | d4 | air |  |
| 5 | -18.1098 | 0.7 | 1.58423 / 30.49 | element 3 |
| 6 | 11.6071 | d6 | air | asphere |
| 7 | 53.8289 | 12.8726 | 1.52542 / 55.78 | element 4 |
| 8 | -14.5655 | 1 | air | asphere |
| 9 | 23.4433 | 34.8807 | 1.52542 / 55.78 | element 5 |
| 10 | -28.7418 | 1.4329 | air |  |
| 11 | infinity | 6.9526 | air | field frame |
| 12 | -12.6182 | 3.6221 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -15.2579 | 1.1803 | air |  |
| 14 | 24.0716 | 8.3376 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -11.3348 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3022 | -2.00833E-04 | 3.41784E-06 | -1.63261E-08 |
| 3 | -0.1825 | -2.54261E-04 | 5.60513E-07 | -3.79136E-09 |
| 6 | -0.0762 | -1.57743E-04 | -3.09431E-06 | 4.76542E-08 |
| 8 | 0.1928 | 4.63808E-05 | -2.97595E-07 | 8.60163E-09 |
| 12 | 0 | -6.08556E-04 | -8.85765E-06 | 0 |
| 14 | 0 | 1.52011E-04 | -1.19503E-06 | 0 |
| 15 | 0 | 1.06106E-04 | 8.55846E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.574 |  | 0.0269 | printed | Numerical data 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.98 |  | 0.0269 | printed | Numerical data 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.68 |  | 0.0269 | printed | Numerical data 4 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 8.612 | mm | 0.017 | printed | Numerical data 4 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 14.706 | mm | 0.029 | printed | Numerical data 4 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 25.218 | mm | 0.05 | printed | Numerical data 4 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 15.01 | mm | 0.03 | printed | Numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.574, 0.980, 1.681 in the positions 1 to 3;
  the light reaches the eye with -0.36 to 0.46 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.47, -0.47, -0.47 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
