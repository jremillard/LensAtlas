# Viewfinder with a wide-angle converter of two lenses

- lens: US5448400A/embodiment-4
- source: US5448400A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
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
- Stop: surface 21.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.063 | 2.69 | 1.49154 / 57.82 | asphere |
| 2 | -27.373 | 0.263 | air |  |
| 3 | 14.004 | 1.04 | 1.49154 / 57.82 |  |
| 4 | 4.418 | 2.82 | air | asphere |
| 5 | -4.938 | 1.03 | 1.49154 / 57.82 | asphere |
| 6 | -9.726 | 1 | air |  |
| 7 | -4.794 | 2.416 | 1.585 / 29.3 |  |
| 8 | 4.761 | 0.3 | air |  |
| 9 | 5.715 | 1.859 | 1.49154 / 57.82 |  |
| 10 | -5.194 | 2.712 | air |  |
| 11 | 10.101 | 2.13 | 1.49154 / 57.82 |  |
| 12 | -29.529 | 4.82 | air |  |
| 13 | 17.798 | 2.52 | 1.49154 / 57.82 |  |
| 14 | -13.587 | 0.1 | air | asphere |
| 15 | infinity | 13.79 | 1.49154 / 57.82 |  |
| 16 | infinity | 4.787 | air |  |
| 17 | 14.981 | 27.5 | 1.49154 / 57.82 | asphere |
| 18 | infinity | 0.3 | air |  |
| 19 | 36.904 | 2.2 | 1.49154 / 57.82 |  |
| 20 | -19.251 | 15 | air |  |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.049 | -7.25E-05 | -9.19E-07 | 7.03E-10 |
| 4 | -0.18 | -7.21E-05 | 4.01E-06 | 1.91E-06 |
| 5 | -0.518 | -6.29E-05 | 9.17E-05 | 8.11E-07 |
| 14 | 2.328 | 6.13E-04 | 7.96E-06 | 0 |
| 17 | -29.343 | 2.45E-04 | -3.88E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.12 | printed | part 134 of the text gives -1 dpt for embodiment 8, which has the same objective |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The index of the last lens is printed as 1.49454 with the Abbe number 57.82. Used here: 1.49154,
  the plastic of all other lenses. With it the light leaves with exactly -1.00 dioptres (with the
  printed index: -0.78).
- The glass of the fourth lens (surface 7) is printed as 1.58500 / 29.30. Used here: 1.49154 /
  57.82, as in US5408361A with the same lens. With the printed glass the light would leave with +3
  dioptres; the text wants -1.
- D of surface 4 is printed as 1.01E-6 here and as 1.91E-6 in the later embodiments and in
  US5408361A. Used here: 1.91E-6.
- The finder of embodiment 1 (nearly the same as the first embodiment of US5408361A) in the
  wide-angle position, with a converter lens (surfaces 7 to 10).
- The table was read by an AI from the text of the patent and traced before it was taken.
