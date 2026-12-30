# Zoom viewfinder, angular magnification 0.42 to 1.31

- lens: US5694244A/embodiment-7
- source: US5694244A
- example: Embodiment 7, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.42 to 1.31 times as large as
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

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 0.42 | 23.7 | 1.5 | 1.5 | 16.05 | 1.5 |
| 2 | not given | not given | 1.7 | 5.27 | 9.47 | 4.11 |
| 3 | 1.3 | 7.1 | 1.5 | 7.27 | 2.4 | 9.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | 22.432 | 2.8 | 1.49176 / 57.4 |  |
| 4 | -26.554 | d4 | air | asphere |
| 5 | -8.504 | 1.4 | 1.49176 / 57.4 | asphere |
| 6 | 10.584 | d6 | air |  |
| 7 | 13.635 | 3 | 1.49176 / 57.4 | asphere |
| 8 | -7 | 0 | air |  |
| 9 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 10 | -11.779 | d10 | air | asphere |
| 11 | infinity | 0.2 | 1.49176 / 57.4 |  |
| 12 | infinity | 19.8 | air |  |
| 13 | 17.929 | 2 | 1.6668 / 33 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 4.4 | air |  |
| 19 | infinity | 34.14 | 1.80518 / 25.4 |  |
| 20 | infinity | 3.15 | air |  |
| 21 | -600.204 | 2.6 | 1.49176 / 57.4 | asphere |
| 22 | -14.118 | 2 | air |  |
| 23 | infinity | 1.2 | 1.49176 / 57.4 |  |
| 24 | infinity | 12 | air |  |
| 25 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 6.5E-05 | 1.28E-08 | 0 |
| 5 | 0 | 7.87E-04 | -5.246E-06 | 0 |
| 7 | 0 | 3.5E-05 | 8.14E-06 | 0 |
| 10 | 0 | 1.57E-04 | 6.93E-06 | 0 |
| 21 | 0 | -5.97E-05 | -2.93E-08 | 2.84E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.42 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.3 |  | 0.055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 15 to 22 |  | 29.36 | mm | 0.12 | printed | printed with the table |
| fo_1 | focal length of surfaces 1 to 14 | position 1 | 12.28 | mm | 0.05 | printed | printed with the table |
| fo_3 | focal length of surfaces 1 to 14 | position 3 | 38.28 | mm | 0.12 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- Object: the head of the table prints -1.0 dioptres for an object 3 m in front of the finder.
- The table was read by a program and not by a person.
