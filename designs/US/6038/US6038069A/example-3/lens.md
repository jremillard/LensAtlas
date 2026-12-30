# Zoom viewfinder with real image, 0.39 to 0.73 times

- lens: US6038069A/example-3
- source: US6038069A
- example: Tables 5 and 6 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Konica Corporation from the patent "Real image type zoom finder". It has 5
elements and 4 aspheric surfaces and shows the scene 0.39 to 0.73 times as large as the bare eye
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
| 1 | 25.6 | 12.78 | 4.52 | 18.6 |
| 2 | 19.5 | 5.86 | 8.35 | 21.69 |
| 3 | 14.5 | 1.8 | 8.28 | 25.82 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.331 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 8.046 | d2 | air | asphere |
| 3 | -13.164 | 1.2 | 1.492 / 57 | element 2, asphere |
| 4 | -9.207 | d4 | air |  |
| 5 | 42.452 | 2.2 | 1.492 / 57 | element 3, asphere |
| 6 | -8.22 | d6 | air |  |
| 7 | infinity | 1.8 | 1.492 / 57 | element 4 |
| 8 | -15.3 | 0.5 | air |  |
| 9 | infinity | 26.5 | 1.52607 / 56 | prism, unfolded |
| 10 | infinity | 0.5 | air |  |
| 11 | 22.2 | 2 | 1.492 / 57 | element 5, asphere |
| 12 | -18.413 | 15 | air |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.015634 | -8.9249E-05 | -4.1148E-05 | 3.3404E-06 |
| 3 | 0.0172 | -0.00068842 | 7.9332E-06 | 4.3503E-06 |
| 5 | -0.00030703 | -0.00026879 | 5.4077E-06 | -2.1615E-07 |
| 11 | -0.24985 | -8.247E-05 | 1.1283E-06 | -1.5922E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.39 |  | 0.01 | printed | Tables 5 and 6 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.53 |  | 0.01 | printed | Tables 5 and 6 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.73 |  | 0.01 | printed | Tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.392, 0.527, 0.726 in the positions 1 to 3;
  the light reaches the eye with -0.95 to -0.83 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
