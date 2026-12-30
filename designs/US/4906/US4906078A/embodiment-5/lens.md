# Zoom viewfinder of a camera

- lens: US4906078A/embodiment-5
- source: US4906078A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder of a camera: the eye looks through it and sees the scene about 0.44 to 0.87 times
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
- Stop: surface 12.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.5 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 11.269 | 0.933 | 11.523 |
| 2 | 5.127 | 10.686 | 7.911 |
| 3 | 0.8 | 20.118 | 2.807 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.4137 | 1.4248 | 1.49216 / 57.5 | element 1 |
| 2 | 16.4468 | d2 | air |  |
| 3 | 15.1289 | 3.8 | 1.49216 / 57.5 | element 2, asphere |
| 4 | -17.1758 | d4 | air |  |
| 5 | 28.3303 | 3 | 1.49216 / 57.5 | element 3, asphere |
| 6 | -33.3135 | d6 | air |  |
| 7 | infinity | 8 | air |  |
| 8 | 37.0672 | 34.0321 | 1.49216 / 57.5 | element 4 |
| 9 | -19.7062 | 0.2101 | air |  |
| 10 | 7.8399 | 2.3824 | 1.49216 / 57.5 | element 5, asphere |
| 11 | 7.9014 | 15.02 | air |  |
| 12 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -4.123 | 1.3895E-04 | -4.666E-06 | 1.3285E-07 | -1.185E-09 |
| 5 | 0 | -2.4951E-04 | 5.7378E-06 | -1.1119E-07 | 3.9585E-10 |
| 10 | 0 | -8.2408E-05 | 3.4134E-08 | -4.2531E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fii | focal length of surfaces 8 to 11 |  | 26.05 | mm | 0.1 | printed | Embodiment 5 in text.md |
| fi_1 | focal length of surfaces 1 to 6 | position 1 | 11.45 | mm | 0.05 | printed | Embodiment 5 in text.md |
| fi_3 | focal length of surfaces 1 to 6 | position 3 | 22.71 | mm | 0.09 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.46 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
