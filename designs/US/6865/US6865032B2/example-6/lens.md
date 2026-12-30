# Zoom viewfinder with real image and prisms, for a camera, example 6

- lens: US6865032B2/example-6
- source: US6865032B2
- example: Example 6 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.3 to 10.3
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.283 to 0.91. The table gives 3 positions.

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
| 1 | 0.28328 | 33.3 | 13.64794 | 1.6752 | 0.57596 |
| 2 | 0.4979 | 18.7 | 7.43182 | 5.57019 | 2.89709 |
| 3 | 0.90979 | 10.3 | 2.61902 | 1.06451 | 12.21557 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.64 | 0.9 | 1.58393 / 30.21 | element 1, asphere |
| 2 | 6.13 | d2 | air |  |
| 3 | 8.16 | 1.8 | 1.4928 / 57.84 | element 2, asphere |
| 4 | -16.16 | d4 | air |  |
| 5 | -8.57 | 2 | 1.4928 / 57.84 | element 3, asphere |
| 6 | -5.42 | d6 | air | asphere |
| 7 | -80.03 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 1.305 | air |  |
| 9 | infinity | 0.15 | air |  |
| 10 | 10.95 | 26.5585 | 1.52542 / 55.78 | element 5 |
| 11 | infinity | 1.619 | air |  |
| 12 | 13.4 | 2.21 | 1.4928 / 57.84 | element 6, asphere |
| 13 | -33.41 | 16.6181 | air |  |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 10.6515 | 6.9488E-04 | -1.6434E-05 | -3.445E-07 | 1.9021E-08 |
| 3 | -0.4703 | -1.9506E-04 | -2.5599E-05 | 3.6028E-06 | -1.5816E-07 |
| 5 | 1.8 | -2.5423E-03 | 1.309E-04 | -3.1269E-05 | 1.3399E-06 |
| 6 | -0.1185 | -1.4951E-03 | 8.9294E-05 | -1.6248E-05 | 6.6969E-07 |
| 7 | 21.8522 | -2.6919E-04 | -9.8453E-05 | 2.0592E-05 | -1.4274E-06 |
| 12 | 0.3323 | -1.6595E-04 | 3.1074E-06 | -1.3513E-07 | 2.6337E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.1944792 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.26, -0.48, 0.064 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
