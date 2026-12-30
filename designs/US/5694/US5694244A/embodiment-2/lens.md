# Zoom viewfinder, angular magnification 0.43 to 1.34

- lens: US5694244A/embodiment-2
- source: US5694244A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1.34 times as large as
without it. The patent's title is "Real-image finder having variable power". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 25.
- Aperture: 3 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.43 | 23.7 | 1.5 | 14.68 | 1.5 |
| 2 | 1.33 | 7.3 | 6.78 | 2.48 | 8.43 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.49176 / 57.4 |  |
| 2 | infinity | 1.49 | air |  |
| 3 | 27 | 1.5 | 1.58547 / 29.9 |  |
| 4 | 10.5 | 0 | air |  |
| 5 | 10.5 | 3.8 | 1.49176 / 57.4 |  |
| 6 | -14.77 | d6 | air | asphere |
| 7 | -6.608 | 1.4 | 1.49176 / 57.4 | asphere |
| 8 | 11.662 | d8 | air | asphere |
| 9 | 18.454 | 2.38 | 1.49176 / 57.4 |  |
| 10 | -10.109 | d10 | air | asphere |
| 11 | infinity | 0.2 | 1.49176 / 57.4 |  |
| 12 | infinity | 19.8 | air |  |
| 13 | 19.138 | 2 | 1.6668 / 33 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 4.4 | air |  |
| 19 | infinity | 34.14 | 1.80518 / 25.4 |  |
| 20 | infinity | 3.15 | air |  |
| 21 | 39.167 | 2.6 | 1.49176 / 57.4 | asphere |
| 22 | -21.558 | 2 | air |  |
| 23 | infinity | 1.2 | 1.49176 / 57.4 |  |
| 24 | infinity | 13.59 | air |  |
| 25 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.366E-04 | -3.31E-07 | 0 |
| 7 | 0 | 9.55E-04 | 6.83E-06 | 0 |
| 8 | 0 | -1.35E-04 | 1.7E-06 | 0 |
| 10 | 0 | 2.46E-04 | 7.2E-07 | 0 |
| 21 | 0 | -3.22E-05 | -5.46E-07 | 4.65E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.43 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.33 |  | 0.007 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 11 to 14 |  | 28.68 | mm | 0.11 | printed | printed with the table |
| fo_1 | focal length of surfaces 1 to 14 | position 1 | 12.33 | mm | 0.05 | printed | printed with the table |
| fo_2 | focal length of surfaces 1 to 14 | position 2 | 38.17 | mm | 0.12 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.96 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- Object: the head of the table prints -1.0 dioptres for an object 3 m in front of the finder.
- The table was read by a program and not by a person.
