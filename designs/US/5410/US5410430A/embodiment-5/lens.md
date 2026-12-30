# Zoom viewfinder, angular magnification 0.34 to 0.86

- lens: US5410430A/embodiment-5
- source: US5410430A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.86 times as large as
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

| position | angular magnification | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 0.34 | 32 | 0.55 | 13.96 | 13.15 |
| 2 | 0.84 | 13 | 1.54 | 2.3 | 23.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -99.016 | 1.5 | 1.58547 / 29.9 | asphere |
| 4 | 16.655 | 3.25 | air | asphere |
| 5 | -6.849 | 1.5 | 1.49176 / 57.4 | asphere |
| 6 | -12.077 | d6 | air | asphere |
| 7 | 6.28 | 2.7 | 1.49176 / 57.4 | asphere |
| 8 | -9.199 | 0.1 | air |  |
| 9 | 18.339 | 1.2 | 1.58547 / 29.9 |  |
| 10 | 6.636 | d10 | air | asphere |
| 11 | 10.714 | 3 | 1.49176 / 57.4 | asphere |
| 12 | infinity | 6.8 | air |  |
| 13 | infinity | 23 | 1.49176 / 57.4 |  |
| 14 | infinity | 2 | air |  |
| 15 | 13.434 | 2.71 | 1.49176 / 57.4 |  |
| 16 | -28.054 | 1.7 | air | asphere |
| 17 | 14.602 | 2.21 | 1.58547 / 29.9 |  |
| 18 | 10 | 10 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.8696527E-04 | 4.7800406E-05 | -5.3602476E-07 |
| 4 | 0 | 3.3563204E-04 | 5.5758065E-05 | 4.1814929E-06 |
| 5 | 0 | -1.834625E-03 | 1.1751226E-04 | -1.2386343E-06 |
| 6 | 0 | -1.2659367E-03 | 5.7233484E-05 | -2.5340844E-07 |
| 7 | 0 | -7.7171759E-04 | -3.1552902E-05 | 3.7181436E-07 |
| 10 | 0 | 7.2323597E-04 | -5.507916E-06 | -1.603189E-06 |
| 11 | 0 | 1.1728471E-04 | -4.6239682E-06 | 0 |
| 16 | 0 | 1.0114791E-04 | -1.3207013E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.84 |  | 0.022 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The table was read by a program and not by a person.
