# Zoom viewfinder with real image, 0.45 to 1.24 times

- lens: US6038069A/example-6
- source: US6038069A
- example: Tables 11 and 12 in text.md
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
elements and 5 aspheric surfaces and shows the scene 0.45 to 1.24 times as large as the bare eye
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
| 2 | 16.4 | 7.83 | 3.95 | 4.42 |
| 3 | 9 | 2.66 | 12.03 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.204 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 11.506 | d2 | air | asphere |
| 3 | 9.072 | 2.4 | 1.492 / 57 | element 2, asphere |
| 4 | -12.07 | d4 | air |  |
| 5 | -18.986 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 12.929 | d6 | air | asphere |
| 7 | -14.817 | 1.8 | 1.492 / 57 | element 4 |
| 8 | -7.819 | 0.2 | air | asphere |
| 9 | 13.85 | 26.5 | 1.52607 / 56 | prism, unfolded |
| 10 | -18.4 | 18.12 | air |  |
| 11 | 20 | 2.5 | 1.492 / 57 | element 5, asphere |
| 12 | -17.52 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.00070008 | -0.00032999 | 2.3929E-05 | -1.0994E-06 |
| 3 | -0.00040081 | -0.00051494 | 3.7414E-06 | -6.1213E-08 |
| 6 | 4.9383e-05 | 3.1034E-05 | -2.0601E-05 | 7.9535E-07 |
| 8 | -1.1112e-05 | 0.0001386 | -2.7505E-06 | 2.9623E-07 |
| 11 | -0.12157 | -8.1014E-05 | 9.8782E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.01 | printed | Tables 11 and 12 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.66 |  | 0.01 | printed | Tables 11 and 12 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.24 |  | 0.01 | printed | Tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.450, 0.662, 1.236 in the positions 1 to 3;
  the light reaches the eye with -0.93 to -0.53 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
