# Zoom viewfinder, angular magnification 0.32 to 0.57

- lens: US5784204A/embodiment-1
- source: US5784204A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.65 to 14.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.32 to 0.57 times as large as without it. The patent's title is "Variable magnification
viewfinder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.32 | 26.65 | 5.932 | 2.694 | 4.34 |
| 2 | 0.456 | 18.55 | 2.501 | 7.917 | 2.551 |
| 3 | 0.57 | 14.2 | 0.8 | 11.164 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -139.739 | 0.8 | 1.49176 / 57.4 | element 1 |
| 2 | 15.247 | d2 | air |  |
| 3 | 9.766 | 3.6 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -10.445 | d4 | air |  |
| 5 | 99.342 | 1.88 | 1.49176 / 57.4 | element 3 |
| 6 | -7.66 | d6 | air | asphere |
| 7 | -7.277 | 0.8 | 1.49176 / 57.4 | element 4 |
| 8 | -9.105 | 0.8 | air |  |
| 9 | infinity | 0.75 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | 0.55 | 1.5168 / 64.2 | element 6 |
| 11 | infinity | 0.95 | air |  |
| 12 | infinity | 27.2 | 1.49176 / 57.2 | element 7 |
| 13 | infinity | 0.2 | 1.5168 / 64.2 | element 8 |
| 14 | infinity | 2.31 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | 28.28 | 4 | 1.49176 / 57.4 | element 9, asphere |
| 17 | -18.831 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.1821609203 | -9.488396404389E-04 | 2.740703243691E-05 | -2.03677498424E-06 | 3.140298388735E-08 |
| 6 | -7.3008514871 | -7.004372790155E-04 | 2.478907148298E-05 | -3.489227134026E-07 | 7.399175490089E-10 |
| 16 | -9.7624438356 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 17 mm behind the last surface | 0.32 |  | 0.0064 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 17 mm behind the last surface | 0.57 |  | 0.0114 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table, 17 mm (EP), is the distance to the pupil of the eye.
- The light leaves with 0.0, 0.0, 0.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
