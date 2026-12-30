# Zoom viewfinder, angular magnification 0.36 to 1.1

- lens: US5257129A/embodiment-4
- source: US5257129A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.36 to
1.1 times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.36 | 31.7 | 9.167 | 8.119 | 5.266 |
| 2 | not given | not given | 3.345 | 7.847 | 11.36 |
| 3 | 1.1 | 11.8 | 1.5 | 1.5 | 19.552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.1109 | 1 | 1.58362 / 30.37 |  |
| 2 | 5.7868 | d2 | air | asphere |
| 3 | 4.5614 | 1.9553 | 1.4923 / 57.71 | asphere |
| 4 | 9.4144 | d4 | air |  |
| 5 | 10.811 | 2 | 1.4923 / 57.71 | asphere |
| 6 | -17.2905 | d6 | air |  |
| 7 | -68.9557 | 10.6673 | 1.4923 / 57.71 | asphere |
| 8 | -27.4038 | 2 | air |  |
| 9 | 13.6488 | 32 | 1.4923 / 57.71 |  |
| 10 | infinity | 1.159 | air |  |
| 11 | 7.018 | 4.2547 | 1.4923 / 57.71 | asphere |
| 12 | 14.888 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.0346E-03 | 1.9328E-05 | -8.9468E-07 |
| 3 | 0 | -2.5383E-03 | 4.8005E-05 | -5.6948E-06 |
| 5 | 0 | -2.2834E-04 | -4.3132E-05 | 3.646E-06 |
| 7 | 0 | -4.9891E-04 | -2.1135E-06 | 7.6789E-07 |
| 11 | 0 | -2.6893E-04 | -2.3144E-06 | -1.2955E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.006 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.1 |  | 0.0132 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.55 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
