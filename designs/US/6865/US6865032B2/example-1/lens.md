# Zoom viewfinder with real image and prisms, for a camera, example 1

- lens: US6865032B2/example-1
- source: US6865032B2
- example: Example 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.7 to 10.3
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.282 to 0.905. The table gives 3 positions.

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
| 1 | 0.28206 | 33.7 | 11.65295 | 4.05674 | 0.43017 |
| 2 | 0.49792 | 18.8 | 5.29364 | 5.54887 | 5.29733 |
| 3 | 0.90451 | 10.3 | 2.19187 | 0.87325 | 13.07471 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.0911 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.73 | d2 | air |  |
| 3 | 8.3181 | 1.5582 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -55.3636 | d4 | air |  |
| 5 | 191.0571 | 2 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -7.9069 | d6 | air | asphere |
| 7 | -299.3629 | 16 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 11.4261 | 26.5585 | 1.52542 / 55.78 | element 5 |
| 11 | infinity | 1.59 | air |  |
| 12 | 13.9989 | 2.2085 | 1.49241 / 57.66 | element 6, asphere |
| 13 | -29.7212 | 16.5051 | air |  |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.0776E-04 | -4.9257E-05 | 2.2184E-06 | -5.0746E-08 |
| 3 | 0 | -5.158E-04 | 1.4629E-05 | -1.4558E-06 | 8.6849E-08 |
| 5 | 0 | -1.5627E-03 | -1.5963E-05 | -3.2245E-07 | -3.8806E-07 |
| 6 | 0 | -9.8635E-04 | -1.247E-05 | -9.6845E-07 | -1.4109E-07 |
| 7 | 0 | -3.3638E-04 | -6.2764E-05 | 1.3224E-05 | -8.0079E-07 |
| 12 | 0 | -1.2112E-04 | 1.9617E-06 | -1.0533E-07 | 2.1184E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.1945488 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.47, -0.42, -0.23 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
