# Zoom viewfinder, angular magnification 0.4 to 1

- lens: US5257129A/embodiment-5
- source: US5257129A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.4 to 1
times as large as without it. The patent's title is "Real image type variable magnification
viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 35.2 | 7.7767 | 10.4797 | 1.0336 |
| 2 | not given | not given | 1.5694 | 9.1024 | 8.6182 |
| 3 | 1 | 14.45 | 1.0336 | 1.2403 | 17.0161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4915 | 1 | 1.58362 / 30.37 |  |
| 2 | 8.2315 | d2 | air | asphere |
| 3 | 8.0982 | 1.5 | 1.4926 / 58.02 | asphere |
| 4 | 14.3806 | d4 | air |  |
| 5 | 28.2145 | 3 | 1.4926 / 58.02 | asphere |
| 6 | -12.5585 | d6 | air |  |
| 7 | 19.2467 | 21 | 1.4926 / 58.02 |  |
| 8 | infinity | 1 | air |  |
| 9 | 20.0986 | 27.333 | 1.4926 / 58.02 |  |
| 10 | infinity | 2 | air |  |
| 11 | 23.4348 | 3 | 1.4926 / 58.02 |  |
| 12 | -20.4661 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -9.5198E-05 | -6.5138E-06 |
| 3 | 0 | -7.8395E-05 | -3.9161E-06 |
| 5 | 0 | -9.9185E-05 | -1.4488E-06 |
| 12 | 0 | -7.0155E-05 | -1.8629E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | Embodiment 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.012 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.30 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
