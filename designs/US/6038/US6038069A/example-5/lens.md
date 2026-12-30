# Zoom viewfinder with real image, 0.46 to 1.27 times

- lens: US6038069A/example-5
- source: US6038069A
- example: Tables 9 and 10 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Konica Corporation from the patent "Real image type zoom finder". It has 5
elements and 5 aspheric surfaces and shows the scene 0.46 to 1.27 times as large as the bare eye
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
| 1 | 23.6 | 14.2 | 0.5 | 1.5 |
| 2 | 15.6 | 6.13 | 5.07 | 5 |
| 3 | 9.1 | 2.3 | 12.4 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.228 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 12.259 | d2 | air | asphere |
| 3 | 9.29 | 2.4 | 1.492 / 57 | element 2, asphere |
| 4 | -12.623 | d4 | air |  |
| 5 | -19.039 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 10.791 | d6 | air | asphere |
| 7 | -52.031 | 1.8 | 1.492 / 57 | element 4 |
| 8 | -10.034 | 0.2 | air | asphere |
| 9 | 13.236 | 26.5 | 1.52607 / 56 | prism, unfolded |
| 10 | -18.4 | 18.12 | air |  |
| 11 | 20 | 2.5 | 1.492 / 57 | element 5, asphere |
| 12 | -17.52 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.038034 | -0.00030006 | 2.1867E-05 | -7.7119E-07 |
| 3 | -0.70424 | -0.00037412 | 5.8537E-06 | -7.6E-08 |
| 6 | 0.4028 | -0.00013088 | -1.55E-05 | 6.6642E-07 |
| 8 | -0.33261 | 8.412E-05 | -9.7784E-06 | 4.0248E-07 |
| 11 | -0.030754 | -7.7891E-05 | -1.4455E-07 | 2.2144E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.46 |  | 0.01 | printed | Tables 9 and 10 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.72 |  | 0.01 | printed | Tables 9 and 10 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.27 |  | 0.01 | printed | Tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.463, 0.719, 1.271 in the positions 1 to 3;
  the light reaches the eye with -0.92 to -0.45 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
