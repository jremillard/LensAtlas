# Zoom viewfinder with real image and prisms, for a camera, example 2

- lens: US6865032B2/example-2
- source: US6865032B2
- example: Example 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 34 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.281 to 0.901. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.2812 | 34 | 13.91988 | 1.53727 | 0.44085 |
| 2 | 0.49636 | 18.9 | 7.46372 | 4.77663 | 3.6577 |
| 3 | 0.90149 | 10.4 | 2.99202 | 1.15391 | 11.75207 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.8517 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.2236 | d2 | air |  |
| 3 | 7.9334 | 1.8 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -27.4904 | d4 | air |  |
| 5 | -33.9608 | 2 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.0357 | d6 | air | asphere |
| 7 | -61.3437 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 12.1465 | 26.5585 | 1.52542 / 55.78 | element 5 |
| 11 | infinity | 1.59 | air |  |
| 12 | 14.871 | 2.2085 | 1.49241 / 57.66 | element 6, asphere |
| 13 | -26.6693 | 16.5051 | air |  |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1446 | 6.6909E-04 | -2.2618E-05 | 4.7659E-07 | -1.0674E-08 |
| 3 | -0.1875 | -2.7003E-04 | -4.3632E-06 | 5.8423E-08 | 1.853E-09 |
| 5 | 0.6878 | -1.3558E-03 | -4.6245E-06 | -1.608E-06 | 5.5281E-08 |
| 6 | -0.2305 | -8.9562E-04 | 1.0077E-05 | -2.1339E-06 | 6.4962E-08 |
| 7 | 4.9934 | -4.9997E-04 | -1.842E-05 | 3.4308E-06 | -1.7383E-07 |
| 12 | 0 | -1.2911E-04 | 2.9236E-06 | -1.2886E-07 | 2.2253E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.1945497 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.47, -0.42, -0.23 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
