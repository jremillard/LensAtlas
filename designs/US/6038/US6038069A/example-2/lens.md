# Zoom viewfinder with real image, 0.39 to 0.69 times

- lens: US6038069A/example-2
- source: US6038069A
- example: Tables 3 and 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Konica Corporation from the patent "Real image type zoom finder". It has 6
elements and 4 aspheric surfaces and shows the scene 0.39 to 0.69 times as large as the bare eye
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
| 1 | 25.6 | 13.2 | 0.8 | 1.2 |
| 2 | 19.5 | 9.58 | 3.53 | 2.09 |
| 3 | 15 | 7.34 | 6.66 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.942 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 6.6 | d2 | air | asphere |
| 3 | 9.207 | 2.2 | 1.492 / 57 | element 2, asphere |
| 4 | -9.8 | d4 | air |  |
| 5 | -10.055 | 1.2 | 1.583 / 30 | element 3 |
| 6 | 27.907 | d6 | air |  |
| 7 | -50.147 | 2.2 | 1.492 / 57 | element 4, asphere |
| 8 | -6.241 | 18.5 | air |  |
| 9 | infinity | 1.8 | 1.492 / 57 | element 5 |
| 10 | -15.3 | 0.5 | air |  |
| 11 | infinity | 26.5 | 1.52607 / 56 | prism, unfolded |
| 12 | infinity | 0.5 | air |  |
| 13 | 22.2 | 2 | 1.492 / 57 | element 6, asphere |
| 14 | -18.413 | 15 | air |  |
| 15 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.62327 | -0.00079139 | -2.5966E-06 | 0 |
| 3 | -0.93237 | -0.00042094 | 4.2357E-06 | 0 |
| 7 | 1.9919 | -0.00063751 | -7.3478E-07 | 0 |
| 13 | -0.24985 | -8.247E-05 | 1.1283E-06 | -1.5922E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.39 |  | 0.01 | printed | Tables 3 and 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.52 |  | 0.01 | printed | Tables 3 and 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.69 |  | 0.01 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.388, 0.522, 0.690 in the positions 1 to 3;
  the light reaches the eye with -0.94 to -0.84 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The text prints one term A8 without saying to which of the surfaces 3 and 13 it belongs. It is
  taken for surface 13, because example 3 has the same eyepiece and gives it there.
- The table was read by an AI from the text of the patent and traced before it was taken.
