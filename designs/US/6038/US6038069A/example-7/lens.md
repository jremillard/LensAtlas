# Zoom viewfinder with real image, 0.36 to 0.87 times

- lens: US6038069A/example-7
- source: US6038069A
- example: Tables 13 and 14 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Konica Corporation from the patent "Real image type zoom finder". It has 5
elements and 5 aspheric surfaces and shows the scene 0.36 to 0.87 times as large as the bare eye
sees it. The picture is formed inside the finder and seen through a single eyepiece lens. All parts
are plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 30 | 13.2 | 0.5 | 1.3 |
| 2 | 21.5 | 6.62 | 4.24 | 4.14 |
| 3 | 13.4 | 4.38 | 9.32 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.47 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 5.95 | d2 | air | asphere |
| 3 | 8.372 | 2.4 | 1.492 / 57 | element 2, asphere |
| 4 | -9.938 | d4 | air |  |
| 5 | -13.417 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 8.828 | d6 | air | asphere |
| 7 | 120.61 | 2.2 | 1.492 / 57 | element 4 |
| 8 | -9.139 | 0.2 | air | asphere |
| 9 | 13 | 24.5 | 1.52607 / 56 | prism, unfolded |
| 10 | -19.2 | 18.6 | air |  |
| 11 | 21.2 | 2.5 | 1.492 / 57 | element 5, asphere |
| 12 | -17.538 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.20053 | -0.00037803 | 1.0551E-05 |
| 3 | -0.085915 | -0.00057659 | 7.0015E-06 |
| 6 | 0.073974 | -0.0003458 | 1.095E-06 |
| 8 | -0.33434 | 5.5523E-05 | 1.1074E-08 |
| 11 | -0.037461 | -8.1956E-05 | 2.6254E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.36 |  | 0.01 | printed | Tables 13 and 14 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.53 |  | 0.01 | printed | Tables 13 and 14 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.87 |  | 0.01 | printed | Tables 13 and 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.359, 0.526, 0.870 in the positions 1 to 3;
  the light reaches the eye with -0.96 to -0.74 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- Radius 1 is printed as -118.470. It is taken as +118.470: the description calls the first lens a
  meniscus with its convex side to the object, and only so do the printed magnifications follow.
- Radius 4 is printed as 9.938. It is taken as -9.938, because the description calls the second lens
  biconvex.
- The table was read by an AI from the text of the patent and traced before it was taken.
