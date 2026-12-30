# Zoom viewfinder, angular magnification 0.38 to 1.15

- lens: US5771119A/embodiment-3
- source: US5771119A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 1.15 times as large as
without it. The patent's title is "Real-image variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.4 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.38 | 24.65 | 2.427 | 15.851 | 4.784 |
| 2 | not given | 14.5 | 6.976 | 9.768 | 6.312 |
| 3 | 1.15 | 8.35 | 5.265 | 2 | 15.801 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.64 | 1.49176 / 57.4 |  |
| 2 | -13.966 | d2 | air | asphere |
| 3 | -10.468 | 1 | 1.49176 / 57.4 |  |
| 4 | 9.441 | d4 | air | asphere |
| 5 | 13.057 | 3.5 | 1.49176 / 57.4 | asphere |
| 6 | -10.842 | d6 | air |  |
| 7 | infinity | 11 | air |  |
| 8 | 14.643 | 4.5 | 1.49176 / 57.4 |  |
| 9 | infinity | 4.8 | air |  |
| 10 | infinity | 25.4 | 1.49176 / 57.4 |  |
| 11 | infinity | 2.45 | air |  |
| 12 | 25.849 | 2.85 | 1.49176 / 57.4 | asphere |
| 13 | -23.123 | 17 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1259317024 | 1.858315927066E-04 | -1.176991788014E-06 | 1.886002009861E-08 | -2.447207585676E-10 |
| 4 | -2.870085435 | -2.833107450246E-04 | -1.400536083201E-05 | 1.684781521962E-06 | -4.876036237906E-08 |
| 5 | -19.84507564 | 6.639650285635E-04 | -3.759975800986E-05 | 1.276614221524E-06 | -1.946339968041E-08 |
| 12 | -6.890823958 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.38 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.15 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 dioptres (1/m; negative: as from an object in front of
  the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.23 dioptres of that.
- The table was read by a program and not by a person.
