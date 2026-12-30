# Zoom viewfinder, angular magnification 0.34 to 0.86

- lens: US5410430A/embodiment-9
- source: US5410430A
- example: Embodiment 9 in text.md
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
| 1 | 0.34 | 32 | 0.55 | 14.21 | 13.15 |
| 2 | 0.86 | 13 | 1.31 | 2.66 | 23.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | -98.824 | 1.5 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 17.749 | 3.35 | air | asphere |
| 5 | -6.317 | 1.5 | 1.49176 / 57.4 | element 3 |
| 6 | -11.268 | d6 | air | asphere |
| 7 | 6.157 | 2.7 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -9.564 | 0.1 | air |  |
| 9 | 12.755 | 1.2 | 1.58547 / 29.9 | element 5 |
| 10 | 5.54 | d10 | air | asphere |
| 11 | 11.413 | 3 | 1.49176 / 57.4 | element 6, asphere |
| 12 | infinity | 6.8 | air |  |
| 13 | infinity | 23 | 1.49176 / 57.4 | element 7 |
| 14 | infinity | 2 | air |  |
| 15 | 14.055 | 2.71 | 1.49176 / 57.4 | element 8 |
| 16 | -27.997 | 1.7 | air | asphere |
| 17 | 14.036 | 2.21 | 1.58547 / 29.9 | element 9 |
| 18 | 10 | 10 | air |  |
| 19 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.4395499E-03 | 6.6191269E-06 | 4.3410326E-09 |
| 4 | 0 | 1.7289019E-03 | 4.0004633E-05 | 2.5275607E-06 |
| 6 | 0 | -1.8272497E-04 | -2.4391092E-05 | 5.6056403E-07 |
| 7 | 0 | -8.3060514E-04 | -2.2185483E-05 | -3.9762888E-07 |
| 10 | 0 | 5.018746E-04 | 1.8080908E-05 | -3.9768757E-06 |
| 11 | 0 | 4.1050257E-04 | -1.110458E-05 | 0 |
| 16 | 0 | 9.605443E-05 | -5.1280855E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.34 |  | 0.0055 | printed | Embodiment 9 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.86 |  | 0.0055 | printed | Embodiment 9 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.99 | 1/m | 0.06 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.99 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves as in
  the other examples of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
