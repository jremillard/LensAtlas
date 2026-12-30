# Viewfinder with a wide-angle converter of two lenses

- lens: US5408361A/first-embodiment-with-wide-converter
- source: US5408361A
- example: First embodiment with the auxiliary lens for the shortest focal length in text.md
- type: viewfinder
- elements: 10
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
| 7 | -5.324 | 2.05 | 1.585 / 29.3 |  |
| 8 | 5.324 | 0.3 | air |  |
| 9 | 6.407 | 1.92 | 1.49154 / 57.82 |  |
| 10 | -6.039 | 3.017 | air |  |
| 11 | 10.101 | 2.13 | 1.49154 / 57.82 |  |
| 12 | -29.529 | 3.58 | air |  |
| 13 | 17.798 | 2.52 | 1.49154 / 57.82 |  |
| 14 | -13.587 | 0.67 | air | asphere |
| 15 | infinity | 14.79 | 1.49154 / 57.82 |  |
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
| fc_1 | focal length of a converter lens | surfaces 7 and 8 alone | -4.3 | mm | 0.06 | printed | part 90 of the text |
| fc_2 | focal length of a converter lens | surfaces 9 and 10 alone | 6.7 | mm | 0.06 | printed | part 90 of the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.05 dioptres of that.
- The index of the last lens is printed as 1.49454 with the Abbe number 57.82. Used here: 1.49154,
  the plastic of all other lenses. With it the light leaves with exactly -1.00 dioptres (with the
  printed index: -0.78).
- C of surface 13 is printed as "88E-6" in the first table. Used here: -3.88E-6, as in the second
  table; D of surface 1 is printed as "7.03E-b 10".
- The wide-angle position with the converter lens (surfaces 7 to 10) in the space behind surface 6.
- The text says that the converter shortens the focal length of the objective from 8.0 to 7.0 mm.
  The table gives 6.39 mm; the converter lenses and the place of the picture fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
