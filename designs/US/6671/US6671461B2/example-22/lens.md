# Zoom viewfinder with a picture inside, 7 elements, 0.71 to 2.031 times

- lens: US6671461B2/example-22
- source: US6671461B2
- example: Numerical data 22 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 26.166 to 9.011
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode finder optical
system". It has 7 elements and 9 aspheric surfaces and shows the scene 0.71 to 2.031 times as large
as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: 16.9035 behind surface 15, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 26.166 | 8.3076 | 1.149 | 11.9688 |
| 2 | 17.592 | 6.0828 | 6.5799 | 8.7628 |
| 3 | 9.011 | 3.0961 | 16.8299 | 1.4995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.9717 | 0.9721 | 1.58423 / 30.49 | element 1 |
| 2 | 9.3965 | d2 | air | asphere |
| 3 | 9.8091 | 4.2874 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -25.4274 | d4 | air | asphere |
| 5 | -16.9121 | 1 | 1.58423 / 30.49 | element 3 |
| 6 | 15.204 | d6 | air | asphere |
| 7 | 40.9744 | 3.5824 | 1.52542 / 55.78 | element 4 |
| 8 | -14.7461 | 0.5 | air | asphere |
| 9 | 21.4998 | 28.4133 | 1.52542 / 55.78 | element 5, asphere |
| 10 | infinity | 1.8195 | air |  |
| 11 | infinity | 2.3065 | air | field frame |
| 12 | 15.5002 | 15.7893 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -35.0088 | 1.9666 | air |  |
| 14 | 27.5692 | 5.086 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -16.2713 | 16.9035 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.296 | 2.42034E-05 | -4.03294E-07 | -3.85761E-10 |
| 3 | -0.2523 | -1.40079E-04 | 9.09631E-08 | -7.25698E-09 |
| 4 | -0.0226 | 2.34829E-05 | 6.60458E-07 | -6.09388E-09 |
| 6 | -0.0504 | -1.07083E-04 | 1.32744E-06 | -4.22406E-09 |
| 8 | 0.1637 | 5.8902E-05 | 2.51165E-07 | 1.03528E-08 |
| 9 | 0.0039 | -3.04882E-06 | 4.78283E-07 | 0 |
| 12 | 0 | -1.19998E-03 | 1.07234E-05 | 0 |
| 14 | 0 | 3.35581E-05 | -1.60128E-07 | 0 |
| 15 | 0 | 7.31972E-05 | 9.93972E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.71 |  | 0.0325 | printed | Numerical data 22 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1.045 |  | 0.0325 | printed | Numerical data 22 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 2.031 |  | 0.0325 | printed | Numerical data 22 in text.md |
| objective_1 | focal length of the objective, surfaces 1 to 10 | position 1 | 10.647 | mm | 0.021 | printed | Numerical data 22 in text.md |
| objective_2 | focal length of the objective, surfaces 1 to 10 | position 2 | 15.663 | mm | 0.031 | printed | Numerical data 22 in text.md |
| objective_3 | focal length of the objective, surfaces 1 to 10 | position 3 | 30.438 | mm | 0.061 | printed | Numerical data 22 in text.md |
| fe | focal length of the eyepiece behind the field frame |  | 14.99 | mm | 0.03 | printed | Numerical data 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye at the eyepoint; the table prints its diameter, 4.000 mm.
- Calculated for an object at infinity: magnifications 0.708, 1.043, 2.051 in the positions 1 to 3;
  the light reaches the eye with -0.32 to 0.89 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.49, -0.49, -0.49 diopters.
- The printed magnification is the focal length of the objective divided by that of the eyepiece;
  the true value for a far object is up to 1.3 % smaller where the light leaves with about -1
  diopter.
- The first half field is that of the wide end. The pupil of the eye has 4 mm.
- The blocks of glass are prisms, drawn straight; the field frame is surface 11.
- The same table is printed in US6862411B2 and US6973266B2 and was compared with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
