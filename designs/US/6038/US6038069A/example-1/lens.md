# Zoom viewfinder with real image, 0.43 to 0.77 times

- lens: US6038069A/example-1
- source: US6038069A
- example: Tables 1 and 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Konica Corporation from the patent "Real image type zoom finder". It has 5
elements and 5 aspheric surfaces and shows the scene 0.43 to 0.77 times as large as the bare eye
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
| 1 | 27.2 | 9.8 | 0.5 | 1 |
| 2 | 20.9 | 6 | 3.11 | 2.19 |
| 3 | 15.9 | 4.56 | 5.74 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.909 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 6.6 | d2 | air | asphere |
| 3 | 7.774 | 2.3 | 1.492 / 57 | element 2, asphere |
| 4 | -8.766 | d4 | air |  |
| 5 | -10.179 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 9.81 | d6 | air | asphere |
| 7 | 60.445 | 2.2 | 1.492 / 57 | element 4 |
| 8 | -7.599 | 0.2 | air | asphere |
| 9 | 18 | 25 | 1.52607 / 56 | prism, unfolded |
| 10 | -18 | 17.6 | air |  |
| 11 | 22.43 | 2.5 | 1.492 / 57 | element 5, asphere |
| 12 | -15.403 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.108 | -0.00039109 | 1.5229E-05 | 0 |
| 3 | -0.0041723 | -0.00074717 | -2.7324E-07 | -1.4758E-09 |
| 6 | 0.078557 | -0.00023902 | -5.8137E-06 | 0 |
| 8 | -3.821 | -0.0008776 | 1.1093E-05 | 0 |
| 11 | -10.2 | -9.2554E-05 | 2.9575E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.43 |  | 0.01 | printed | Tables 1 and 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.57 |  | 0.01 | printed | Tables 1 and 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.77 |  | 0.01 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.425, 0.572, 0.765 in the positions 1 to 3;
  the light reaches the eye with -0.94 to -0.80 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The text prints one term A8 without saying to which of the surfaces 3 and 11 it belongs. It is
  taken for surface 3; for surface 11 the result is the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
