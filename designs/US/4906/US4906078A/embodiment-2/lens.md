# Zoom viewfinder of a camera

- lens: US4906078A/embodiment-2
- source: US4906078A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene about 0.5 to 1.28 times
as large as without it (calculated). The patent's title is "Variable magnification viewfinder".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.5 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d8 | d10 |
|---|---|---|---|
| 1 | 34.185 | 1 | 15.651 |
| 2 | 19.304 | 18.512 | 13.02 |
| 3 | 5.465 | 33.87 | 11.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.447 | 1.56 | 1.49216 / 57.5 | element 1 |
| 2 | 18.75 | d2 | air |  |
| 3 | 18.46 | 3.7 | 1.51633 / 64.15 | element 2 |
| 4 | -26.042 | 1 | air |  |
| 5 | -17.15 | 1.34 | 1.72342 / 37.95 | element 3 |
| 6 | 46.405 | 1 | air |  |
| 7 | 71.4328 | 3.5 | 1.49216 / 57.5 | element 4, asphere |
| 8 | -14.034 | d8 | air |  |
| 9 | 18.569 | 3.1 | 1.49216 / 57.5 | element 5 |
| 10 | -90.8889 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49216 / 57.5 | element 6 |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 37 | 1.49216 / 57.5 | element 7 |
| 14 | infinity | 0.7 | air |  |
| 15 | 37.703 | 4.5 | 1.69895 / 30.12 | element 8 |
| 16 | -27.78 | 0.5 | air |  |
| 17 | 16.304 | 5.8 | 1.51633 / 64.15 | element 9 |
| 18 | -19.11 | 1.3 | 1.80518 / 25.43 | element 10 |
| 19 | 26.517 | 15 | air |  |
| 20 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -4.1861E-05 | 2.6746E-07 | -5.933E-09 |
| 10 | 0 | 2.1247E-05 | -1.0853E-08 | -2.7821E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fii | focal length of surfaces 11 to 19 |  | 22.99 | mm | 0.09 | printed | Embodiment 2 in text.md |
| fi_1 | focal length of surfaces 1 to 10 | position 1 | 11.5 | mm | 0.05 | printed | Embodiment 2 in text.md |
| fi_3 | focal length of surfaces 1 to 10 | position 3 | 29.33 | mm | 0.12 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The text leaves out the thickness of surface 18 (the last lens). It is calculated from the printed
  focal length of the eyepiece, 22.99 mm: 1.3 mm. The light then leaves nearly parallel at all
  positions, which confirms it. The focal length of surfaces 11 to 19 is therefore no test of the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
