# Viewfinder with a wide-angle converter of one lens

- lens: US5408361A/second-embodiment-with-wide-converter
- source: US5408361A
- example: Second embodiment with the auxiliary lens for the shortest focal length in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd.: the eye looks through it. The patent's title is "Focal length
transitional method, auxiliary lens for transiting focal lengths, and lens system and finder having
focal length transitional function".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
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
| 6 | -9.726 | 1.977 | air |  |
| 7 | -4.525 | 5.419 | 1.585 / 29.3 |  |
| 8 | -8.332 | 0.891 | air |  |
| 9 | 10.101 | 2.13 | 1.49154 / 57.82 |  |
| 10 | -29.529 | 3.58 | air |  |
| 11 | 17.798 | 2.52 | 1.49154 / 57.82 |  |
| 12 | -13.587 | 0.67 | air | asphere |
| 13 | infinity | 14.79 | 1.49154 / 57.82 |  |
| 14 | infinity | 4.22 | air |  |
| 15 | 15.957 | 27.5 | 1.49154 / 57.82 | asphere |
| 16 | infinity | 0.3 | air |  |
| 17 | 36.904 | 2.2 | 1.49154 / 57.82 |  |
| 18 | -18.301 | 15 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.049 | -7.25E-05 | -9.19E-07 | 7.03E-10 |
| 4 | -0.18 | -7.21E-05 | 4.01E-06 | 1.91E-06 |
| 5 | -0.518 | -6.29E-05 | 9.17E-05 | 8.11E-07 |
| 12 | 2.328 | 6.13E-04 | 7.96E-06 | 0 |
| 15 | -29.343 | 2.45E-04 | -3.88E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fc | focal length of a converter lens | surfaces 7 and 8 alone | -35.66 | mm | 0.02 | printed | part 131 of the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The index of the last lens is printed as 1.49454 with the Abbe number 57.82. Used here: 1.49154,
  the plastic of all other lenses. With it the light leaves with exactly -1.00 dioptres (with the
  printed index: -0.78).
- K of surface 10 is printed as "2,328". Used here: 2.328.
- The wide-angle position with the converter lens (surfaces 7 and 8) in the space behind surface 6.
- The focal length of the objective with the converter is printed as 5.39 mm, a misprint of 6.39:
  the table gives 6.390, and the focal length of the converter fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
