# Zoom viewfinder with real image and prisms, for a camera, example 7

- lens: US6865032B2/example-7
- source: US6865032B2
- example: Example 7 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 38.6 to 18.4
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.255 to 0.511. The table gives 3 positions.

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
| 1 | 0.25504 | 38.6 | 14.93313 | 0.74729 | 0.51958 |
| 2 | 0.36074 | 26 | 10.85771 | 3.96274 | 1.37955 |
| 3 | 0.51059 | 18.4 | 7.13029 | 5.00685 | 4.06086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.1379 | 0.8 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.4942 | d2 | air |  |
| 3 | 7.2467 | 1.6 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -35.2434 | d4 | air |  |
| 5 | -11.7752 | 1.4 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -5.6824 | d6 | air | asphere |
| 7 | -55.6719 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6709 | 26.5585 | 1.52542 / 55.78 | element 5 |
| 11 | infinity | 1.59 | air |  |
| 12 | 13.4799 | 2.2085 | 1.49241 / 57.66 | element 6, asphere |
| 13 | -32.3369 | 16.5051 | air |  |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.9636 | 7.6195E-04 | -2.0614E-05 | -2.2491E-07 | 1.8818E-08 |
| 3 | -0.2552 | -2.997E-04 | -3.5428E-05 | 1.0106E-05 | -8.5473E-07 |
| 5 | 2.9499 | -3.4133E-03 | 4.6222E-05 | -3.0059E-05 | 1.1889E-06 |
| 6 | -0.5439 | -2.4817E-03 | 5.1303E-06 | -1.0905E-05 | 1.482E-07 |
| 7 | 34.5569 | -3.9465E-04 | -7.2651E-06 | 4.8937E-06 | -4.46E-07 |
| 12 | 0.2635 | -1.5685E-04 | 2.5202E-06 | -8.7359E-08 | 1.5559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 1.9998001 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.48, -0.46, -0.41 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
