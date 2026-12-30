# Zoom viewfinder, angular magnification 0.33 to 0.86

- lens: US5410430A/embodiment-8
- source: US5410430A
- example: Embodiment 8, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.33 to 0.86 times as large as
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
- Stop: surface 21.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 0.33 | 33 | 0.55 | 13.93 | 10.94 |
| 2 | 0.86 | 13 | 1.07 | 1.87 | 22.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -100.839 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 21.799 | 2.48 | air | asphere |
| 5 | 6.367 | 1.31 | 1.49176 / 57.4 | asphere |
| 6 | 4.535 | d6 | air | asphere |
| 7 | 9.495 | 2.47 | 1.49176 / 57.4 | asphere |
| 8 | -6.246 | 0.1 | air |  |
| 9 | -6.336 | 1 | 1.58547 / 29.9 |  |
| 10 | -11.983 | d10 | air | asphere |
| 11 | 6.387 | 2.5 | 1.49176 / 57.4 | asphere |
| 12 | 7.5 | 2.34 | air |  |
| 13 | 9.67 | 1.59 | 1.49176 / 57.4 | asphere |
| 14 | infinity | 6.8 | air |  |
| 15 | infinity | 23 | 1.49176 / 57.4 |  |
| 16 | infinity | 2.5 | air |  |
| 17 | 13.251 | 2.9 | 1.49176 / 57.4 |  |
| 18 | -31.119 | 1.7 | air | asphere |
| 19 | 10.314 | 2.21 | 1.58547 / 29.9 |  |
| 20 | 7.508 | 10 | air |  |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.4976894E-03 | 2.5977485E-05 | -5.1104385E-07 |
| 4 | 0 | 1.5857079E-03 | 1.0468463E-04 | 2.3705531E-06 |
| 5 | 0 | -5.288438E-03 | 3.2149309E-04 | -8.9057325E-06 |
| 6 | 0 | -7.3605553E-03 | 3.767545E-04 | -1.6713831E-05 |
| 7 | 0 | 2.0012475E-05 | 4.0581101E-05 | -9.3440578E-07 |
| 10 | 0 | 3.7204494E-04 | 2.1635942E-05 | 5.1862788E-07 |
| 11 | 0 | -6.560444E-05 | -7.7682462E-06 | 0 |
| 13 | 0 | -2.8313026E-03 | 1.2174047E-04 | -2.2515717E-06 |
| 18 | 0 | 8.4839627E-05 | -1.2225598E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.33 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.86 |  | 0.0055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.02 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The table was read by a program and not by a person.
