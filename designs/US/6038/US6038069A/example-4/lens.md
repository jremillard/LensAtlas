# Zoom viewfinder with real image, 0.47 to 1.37 times

- lens: US6038069A/example-4
- source: US6038069A
- example: Tables 7 and 8 in text.md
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
elements and 5 aspheric surfaces and shows the scene 0.47 to 1.37 times as large as the bare eye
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
| 2 | 14.5 | 6.5 | 4.98 | 4.72 |
| 3 | 8.5 | 2.22 | 12.49 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.473 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 11.693 | d2 | air | asphere |
| 3 | 8.786 | 2.4 | 1.492 / 57 | element 2, asphere |
| 4 | -11.55 | d4 | air |  |
| 5 | -26.174 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 10.813 | d6 | air | asphere |
| 7 | -49.071 | 1.8 | 1.492 / 57 | element 4 |
| 8 | -11.648 | 0.2 | air | asphere |
| 9 | 15.544 | 26.5 | 1.52607 / 56 | prism, unfolded |
| 10 | -18.4 | 18.21 | air |  |
| 11 | 20.104 | 2.51 | 1.492 / 57 | element 5, asphere |
| 12 | -17.611 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.039188 | -0.0003467 | 2.4191E-05 | -8.9311E-07 |
| 3 | -0.71064 | -0.00047347 | 1.0121E-05 | -2.9203E-07 |
| 6 | 0.40386 | -0.00013539 | -1.1877E-05 | 5.4892E-07 |
| 8 | -0.32265 | 0.00010642 | -7.4718E-06 | 3.0574E-07 |
| 11 | -0.030754 | -7.6692E-05 | -1.4086E-07 | 2.1357E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.47 |  | 0.01 | printed | Tables 7 and 8 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.78 |  | 0.01 | printed | Tables 7 and 8 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.37 |  | 0.01 | printed | Tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.463, 0.778, 1.364 in the positions 1 to 3;
  the light reaches the eye with -0.93 to -0.31 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The headings of the aspheric terms of surfaces 2 and 8 run together in the text. The terms were
  given to the surfaces as in example 5, and the picture is sharp this way only.
- The table was read by an AI from the text of the patent and traced before it was taken.
