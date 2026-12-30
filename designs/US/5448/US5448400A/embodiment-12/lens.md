# Zoom viewfinder with prisms for total reflection

- lens: US5448400A/embodiment-12
- source: US5448400A
- example: Embodiment 12 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd.: the eye looks through it. The patent's title is "Zoom finder of
real image type and real image type zoom finder capable of making magnification transition".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d6 | d8 | d10 |
|---|---|---|---|---|
| 1 | 0.263 | 8.287 | 3.58 | 0.67 |
| 2 | 4.108 | 4.442 | 3 | 1.25 |
| 3 | 8.287 | 0.263 | 3.58 | 0.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.063 | 2.69 | 1.49154 / 57.82 | asphere |
| 2 | -27.373 | d2 | air |  |
| 3 | 14.004 | 1.04 | 1.49154 / 57.82 |  |
| 4 | 4.418 | 2.82 | air | asphere |
| 5 | -4.938 | 1.03 | 1.49154 / 57.82 | asphere |
| 6 | -9.726 | d6 | air |  |
| 7 | 10.101 | 2.13 | 1.49154 / 57.82 |  |
| 8 | -29.529 | d8 | air |  |
| 9 | 17.798 | 2.52 | 1.49154 / 57.82 |  |
| 10 | -13.587 | d10 | air | asphere |
| 11 | infinity | 15.13 | 1.5258 / 52.1 |  |
| 12 | infinity | 5.13 | air |  |
| 13 | 17.069 | 27.5 | 1.5258 / 52.1 | asphere |
| 14 | infinity | 0.3 | air |  |
| 15 | 36.904 | 2.2 | 1.49154 / 57.82 |  |
| 16 | -19.251 | 15 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.049 | -7.25E-05 | -9.19E-07 | 7.03E-10 |
| 4 | -0.18 | -7.21E-05 | 4.01E-06 | 1.91E-06 |
| 5 | -0.518 | -6.29E-05 | 9.17E-05 | 8.11E-07 |
| 10 | 2.328 | 6.13E-04 | 7.96E-06 | 0 |
| 13 | -38.343 | 2.45E-04 | -3.88E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.12 | printed | part 134 of the text gives -1 dpt for embodiment 8, which has the same objective |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.06 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye) at the 3 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 3 mm diameter leave within 0.21 dioptres of that.
- The index of the last lens is printed as 1.49454 with the Abbe number 57.82. Used here: 1.49154,
  the plastic of all other lenses. With it the light leaves with exactly -1.00 dioptres (with the
  printed index: -0.78).
- The glass of the fourth lens (surface 7) is printed as 1.58500 / 29.30. Used here: 1.49154 /
  57.82, as in US5408361A with the same lens. With the printed glass the light would leave with +3
  dioptres; the text wants -1.
- The line of surface 4 is damaged ("A=0.21 E-5") and d6 of the last position is printed as 0.283.
  Used here: the values of the other embodiments.
- Prisms of a glass with a higher index, so that all light is totally reflected. The exit pupil is 3
  mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
