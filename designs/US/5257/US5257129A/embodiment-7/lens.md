# Zoom viewfinder, angular magnification 0.4 to 1

- lens: US5257129A/embodiment-7
- source: US5257129A
- example: Embodiment 7 in text.md
- type: viewfinder
- elements: 7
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
- Stop: surface 15.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.4 | 34.05 | 10.7072 | 10.4778 | 1.0476 |
| 2 | not given | not given | 2.2903 | 9.8806 | 10.0618 |
| 3 | 1 | 15.1 | 1.0476 | 1.2571 | 19.9279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.4569 | 1 | 1.58362 / 30.37 |  |
| 2 | 9.4437 | d2 | air | asphere |
| 3 | 8.6246 | 1 | 1.58362 / 30.37 | asphere |
| 4 | 5.3498 | 0.322 | air |  |
| 5 | 5.849 | 2.5 | 1.4926 / 58.02 |  |
| 6 | 21.2335 | d6 | air |  |
| 7 | 40.4837 | 3 | 1.4926 / 58.02 | asphere |
| 8 | -14.1926 | d8 | air |  |
| 9 | 15.2484 | 21 | 1.4926 / 58.02 |  |
| 10 | infinity | 1 | air |  |
| 11 | 28.0845 | 27.333 | 1.4926 / 58.02 |  |
| 12 | infinity | 2 | air |  |
| 13 | 19.3831 | 3 | 1.4926 / 58.02 |  |
| 14 | -24.5371 | 15 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -1.008E-04 | -3.181E-06 |
| 3 | 0 | 5.1364E-05 | 5.0722E-06 |
| 7 | 0 | -5.3609E-05 | -2.0101E-06 |
| 14 | 0 | -7.2341E-05 | -4.6351E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | Embodiment 7 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.012 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.32 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
