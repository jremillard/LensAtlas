# Zoom viewfinder, angular magnification 0.35 to 0.88

- lens: US5410430A/embodiment-4
- source: US5410430A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- half_field_deg: 32 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.35 to 0.88 times as large as
without it. The patent's title is "Variable power view finder". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 19.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 0.35 | 32 | 3.54 | 13.24 | 15.73 |
| 2 | 0.88 | 13 | 3.95 | 1.48 | 27.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49176 / 57.4 | element 1 |
| 2 | infinity | 1.5 | air |  |
| 3 | 52106.692 | 1.5 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 14.805 | d4 | air | asphere |
| 5 | -6.388 | 1.23 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -12.009 | d6 | air |  |
| 7 | 10.632 | 3.62 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -5.201 | 0.02 | air |  |
| 9 | -5.201 | 1.2 | 1.58547 / 29.9 | element 5 |
| 10 | -9.577 | d10 | air | asphere |
| 11 | 11.694 | 2.84 | 1.49176 / 57.4 | element 6, asphere |
| 12 | infinity | 3 | air |  |
| 13 | infinity | 23.14 | 1.49176 / 57.4 | element 7 |
| 14 | infinity | 1.3 | air |  |
| 15 | 22.896 | 2.74 | 1.49176 / 57.4 | element 8, asphere |
| 16 | -18.545 | 1.65 | air |  |
| 17 | infinity | 1 | 1.49176 / 57.4 | element 9 |
| 18 | infinity | 11.4 | air |  |
| 19 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.33982E-05 | 3.2426E-05 | -2.47294E-07 |
| 4 | 0 | -9.85852E-06 | 1.70425E-05 | 1.9647E-06 |
| 5 | 0 | 3.70145E-04 | -1.2791E-05 | 1.03599E-06 |
| 7 | 0 | -6.71009E-05 | 7.50371E-06 | 9.9663E-09 |
| 10 | 0 | 3.26686E-04 | -1.20124E-06 | 2.95497E-07 |
| 11 | 0 | 2.58055E-03 | -2.15092E-04 | 4.57085E-06 |
| 15 | 0 | -8.56509E-05 | 3.31333E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.0055 | printed | Embodiment 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.88 |  | 0.0055 | printed | Embodiment 4 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.103 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.09 to -1.05 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves as in
  the other examples of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
