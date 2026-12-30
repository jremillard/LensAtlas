# Zoom viewfinder, angular magnification 0.417 to 1.179

- lens: US5712727A/table-2
- source: US5712727A
- example: Table 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.5635 to 8.354
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.417 to 1.179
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.7 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.417 | 25.5635 | 10.3667 | 2.6202 |
| 2 | 0.795 | not given | 3.7836 | 6.2642 |
| 3 | 1.179 | 8.354 | 1.4117 | 9.975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.7796 | 1.2 | 1.583 / 29.9 | element 1 |
| 2 | 12.0723 | d2 | air | asphere |
| 3 | 11.7052 | 2 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -12.1747 | 1 | air |  |
| 5 | 20.3123 | 2 | 1.49108 / 57.57 | element 3 |
| 6 | -10.852 | d6 | air |  |
| 7 | -28.207 | 1 | 1.583 / 29.9 | element 4 |
| 8 | 7.856 | 9.4 | air |  |
| 9 | 11.3411 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 10 | -13.04 | 2.8 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.74 | glass plate or prism |
| 12 | infinity | 7.4 | air |  |
| 13 | infinity | 16.2 | 1.525 / 51.02 | glass plate or prism |
| 14 | -19.996 | 1 | air |  |
| 15 | 25.703 | 2 | 1.49108 / 57.57 | element 6 |
| 16 | -71.393 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 2 | -7.37 | 0 | 0 |
| 3 | -11.88 | -1.24E-06 | 4.63E-08 |
| 9 | -3.5 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.417 |  | 0.0083 | printed | Table 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.795 |  | 0.0159 | printed | Table 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.179 |  | 0.0236 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponents of C8 and C10 of surface 3 are missing in the text ("-1.24 x 10" and "4.63 x 10").
  10^-6 and 10^-8 are taken: of all pairs only these keep the light to the edge of the field near -1
  dioptre at all positions.
- The patent uses kappa = K + 1.
- The light leaves with -1.2, -1.2, -1.2 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
