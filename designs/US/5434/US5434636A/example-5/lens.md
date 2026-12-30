# Zoom viewfinder, angular magnification 0.47 to 1.18

- lens: US5434636A/example-5
- source: US5434636A
- example: Example 5 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it and sees the
scene 0.47 to 1.18 times as large as without it. The patent's title is "Real image type view
finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 19.
- Aperture: 3 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 0.47 | 23.9 | 3.55 | 18.89 | 16.95 |
| 2 | 1.18 | 8.9 | 3.38 | 3.42 | 32.59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.8 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | -22.621 | 1.1 | 1.58547 / 29.9 | asphere |
| 4 | 26.612 | d4 | air |  |
| 5 | 30.552 | 1.85 | 1.49176 / 57.4 | asphere |
| 6 | -7.647 | 0.29 | air |  |
| 7 | -6.077 | 1.17 | 1.58547 / 29.9 |  |
| 8 | -7.534 | d8 | air | asphere |
| 9 | 19.176 | 3.7 | 1.49176 / 57.4 |  |
| 10 | -24.593 | 2.11 | air | asphere |
| 11 | infinity | 3.5 | 1.58547 / 29.9 |  |
| 12 | infinity | 4.27 | air |  |
| 13 | infinity | 21.8 | 1.49176 / 57.4 |  |
| 14 | infinity | 1.9 | air |  |
| 15 | 24.735 | 2.6 | 1.49176 / 57.4 | asphere |
| 16 | -18.565 | 1.4 | air |  |
| 17 | 7.766 | 1.4 | 1.49176 / 57.4 |  |
| 18 | 7.245 | 12 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.8503E-05 | 1.2817E-06 | -7.9083E-08 |
| 5 | 0 | -3.4063E-04 | -4.667E-06 | -3.669E-07 |
| 8 | 0 | -1.7297E-04 | -3.309E-06 | -2.455E-07 |
| 10 | 0 | 3.2773E-04 | -2.9546E-06 | 0 |
| 15 | 0 | -8.0176E-05 | 3.4344E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.47 |  | 0.012 | printed | tables 5 and 12 |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.18 |  | 0.012 | printed | tables 5 and 12 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.98 | 1/m | 0.1 | printed | tables 5 and 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.98 dioptres (1/m; negative: as from an object in front
  of the eye) at the 2 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 3 mm diameter leave within 0.03 dioptres of that.
- Table 12 gives "diopter (3 m)", so the object is 3 m away.
- The printed diameter of the pupil of the eye is 3.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
