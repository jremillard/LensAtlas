# Zoom viewfinder, angular magnification 0.38 to 1.087

- lens: US5712727A/table-1
- source: US5712727A
- example: Table 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.482 to 8.914
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.38 to 1.087
times as large as without it. The patent's title is "Real-image zoom finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.38 | 27.482 | 10.9922 | 0.5672 |
| 2 | 0.758 | not given | 2.8734 | 4.5229 |
| 3 | 1.087 | 8.914 | 0.4039 | 7.9611 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6993 | 1.2 | 1.5741 / 35.1 | element 1 |
| 2 | 12.7338 | d2 | air | asphere |
| 3 | 12.4737 | 2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -12.1173 | 1 | air |  |
| 5 | 13.5975 | 2 | 1.49108 / 57.57 | element 3 |
| 6 | -23.6205 | d6 | air |  |
| 7 | -21.0923 | 1 | 1.5741 / 35.1 | element 4 |
| 8 | 13.8478 | 9.5 | air |  |
| 9 | 10.1884 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 10 | -17.0994 | 5.22 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.74 | glass plate or prism |
| 12 | infinity | 7.4 | air |  |
| 13 | infinity | 16.2 | 1.49108 / 57.57 | glass plate or prism |
| 14 | -19.996 | 1 | air |  |
| 15 | 24.493 | 2 | 1.49108 / 57.57 | element 6 |
| 16 | -72.9211 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -4.72 | 0 |
| 3 | -6.14 | -3.75E-07 |
| 9 | -3.5 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.38 |  | 0.0076 | printed | Table 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.758 |  | 0.0152 | printed | Table 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.087 |  | 0.0217 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of C8 of surface 3 is missing in the text ("-3.75 x 10"). 10^-7 is taken, because the
  light to the edge of the field then stays most nearly at -1 dioptre at all positions. 10^-8 would
  do nearly the same.
- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
