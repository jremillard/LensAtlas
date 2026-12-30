# Zoom viewfinder, angular magnification 0.4 to 0.73

- lens: US5231534A/embodiment-4
- source: US5231534A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.4 to
0.73 times as large as without it. The patent's title is "Real image mode variable magnification
finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 11.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.4 | 27.65 | 11.068 | 1 |
| 2 | not given | not given | 8.225 | 3.061 |
| 3 | 0.73 | 14.65 | 5.827 | 6.242 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.3175 | 1 | 1.58423 / 30.49 |  |
| 2 | 5.2759 | d2 | air | asphere |
| 3 | 7.7737 | 2.932 | 1.49241 / 57.66 |  |
| 4 | -8.0406 | d4 | air | asphere |
| 5 | -24.906 | 29 | 1.58423 / 30.49 | asphere |
| 6 | infinity | 1 | air |  |
| 7 | 11.453 | 2.04 | 1.49241 / 57.66 |  |
| 8 | infinity | 19.418 | air |  |
| 9 | 11.4695 | 2.567 | 1.49241 / 57.66 | asphere |
| 10 | -208.5849 | 20 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 6.1011E-05 | -4.8497E-05 | 5.2489E-07 |
| 4 | 0 | 7.0968E-04 | 8.7197E-06 | -2.568E-07 |
| 5 | 0 | -4.3545E-04 | 1.1683E-05 | 1.7403E-06 |
| 9 | 0 | -1.1459E-04 | -5.4677E-07 | -2.5638E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.006 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.73 |  | 0.00876 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.22 dioptres of that.
- The distance of the object is not printed. 3000 mm is taken because the light then leaves with
  nearly the same convergence, -0.5 dioptres, at every position.
- The radius of surface 7 is printed as -11.453. Used here: +11.453. With the printed sign the
  magnifications are 0.363 and 0.661 (printed 0.40 and 0.73) and the light leaves with a changing
  convergence; with plus everything agrees, and the text calls this lens a field lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
