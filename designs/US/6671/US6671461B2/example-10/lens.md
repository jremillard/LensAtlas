# Zoom viewfinder with a picture inside, 7 elements, 0.686 to 2.019 times

- lens: US6671461B2/example-10
- source: US6671461B2
- example: Numerical data 10 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.7 to 8.889
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 6 aspheric surfaces and shows the scene 0.686 to 2.019 times as large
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
| 1 | 26.7 | 25.8585 | 1 | 3.2733 |
| 2 | 15.294 | 12.8666 | 9.331 | 5.0026 |
| 3 | 8.889 | 7.9 | 20.305 | 1.7063 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.4073 | 1.3547 | 1.58423 / 30.49 | element 1 |
| 2 | 15.7324 | d2 | air | asphere |
| 3 | 14.1173 | 4.2036 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -19.7136 | d4 | air |  |
| 5 | -21.3268 | 1 | 1.58423 / 30.49 | element 3 |
| 6 | 15.4585 | d6 | air | asphere |
| 7 | 47.9547 | 14.7087 | 1.52542 / 55.78 | element 4 |
| 8 | -16.9222 | 0.5 | air | asphere |
| 9 | 40.5011 | 39.7256 | 1.52542 / 55.78 | element 5 |
| 10 | -22.467 | 4.0295 | air |  |
| 11 | infinity | 7.6484 | air | field frame |
| 12 | -6.8411 | 3.0616 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -9.5101 | 1.9354 | air |  |
| 14 | 16.4813 | 5.2395 | 1.497 / 81.54 | element 7 |
| 15 | -12.4181 | 15.7651 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.3019 | -1.03082E-04 | 1.18309E-06 | -3.69689E-09 |
| 3 | -0.1784 | -1.31901E-04 | 1.62576E-07 | -5.25998E-10 |
| 6 | -0.076 | -7.29856E-05 | -1.57784E-06 | 2.8595E-08 |
| 8 | 0.194 | 3.47928E-05 | 5.46298E-08 | 1.4014E-09 |
| 12 | 0 | -2.29965E-04 | -5.49255E-06 | 0 |
| 15 | 0 | 1.23613E-04 | 7.32239E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.686 |  | 0.0323 | printed | Numerical data 10 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.177 |  | 0.0323 | printed | Numerical data 10 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.019 |  | 0.0323 | printed | Numerical data 10 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.29 | mm | 0.021 | printed | Numerical data 10 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 17.65 | mm | 0.035 | printed | Numerical data 10 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.261 | mm | 0.061 | printed | Numerical data 10 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 14.99 | mm | 0.03 | printed | Numerical data 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.687, 1.178, 2.017 in the positions 1 to 3;
  the light reaches the eye with -0.34 to 0.85 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.49, -0.49, -0.49 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
