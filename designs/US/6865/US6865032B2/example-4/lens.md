# Zoom viewfinder with real image and prisms, for a camera, example 4

- lens: US6865032B2/example-4
- source: US6865032B2
- example: Example 4 in text.md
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
| 1 | 0.2812 | 34 | 14.40449 | 1.39613 | 0.49738 |
| 2 | 0.49636 | 18.9 | 7.97803 | 5.12719 | 3.19286 |
| 3 | 0.90149 | 10.4 | 3.2548 | 1.26638 | 11.77683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.5331 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 6.1924 | d2 | air |  |
| 3 | 8.0577 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -21.4306 | d4 | air |  |
| 5 | -27.209 | 1.4 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.606 | d6 | air | asphere |
| 7 | -74.4881 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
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
| 1 | 4.9278 | 6.4599E-04 | -2.6805E-05 | 1.0757E-06 | -3.0026E-08 |
| 3 | -0.2283 | -2.802E-04 | 1.4291E-05 | -3.2097E-06 | 1.1019E+00 |
| 5 | 2.8222 | -1.7326E-03 | -1.9295E-06 | 1.8544E-06 | -6.4513E-08 |
| 6 | -0.4983 | -1.4325E-03 | 2.2979E-05 | -1.5442E-06 | 3.4532E-08 |
| 7 | 30.3473 | -4.8444E-04 | -3.098E-05 | 7.377E-06 | -4.9838E-07 |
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
