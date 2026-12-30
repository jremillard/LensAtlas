# Zoom viewfinder with real image and prisms, for a camera, example 3

- lens: US6865032B2/example-3
- source: US6865032B2
- example: Example 3 in text.md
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
| 1 | 0.2812 | 34 | 14.8096 | 0.56953 | 0.51888 |
| 2 | 0.49636 | 18.9 | 8.50061 | 6.37074 | 1.02666 |
| 3 | 0.90149 | 10.4 | 3.14673 | 1.58163 | 11.16964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -278.8859 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 5.891 | d2 | air |  |
| 3 | 9.2024 | 1.8 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -12.355 | d4 | air |  |
| 5 | -15.0674 | 2 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -8.4361 | d6 | air | asphere |
| 7 | -155.7875 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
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
| 1 | -8.5185 | 5.8854E-04 | -3.6849E-05 | 1.6971E-06 | -3.6526E-08 |
| 3 | -0.4315 | -3.3893E-04 | 3.2984E-05 | -4.5129E-06 | 1.805E-07 |
| 5 | 2.6021 | -1.5683E-03 | 7.3931E-05 | -4.9558E-06 | 1.3062E-08 |
| 6 | 0.2767 | -1.1918E-03 | 4.8692E-05 | -3.2635E-06 | 5.4969E-08 |
| 7 | 29.4891 | -4.0078E-04 | -4.7622E-05 | 5.7449E-06 | -2.5333E-07 |
| 12 | 0 | -1.2911E-04 | 2.9236E-06 | -1.2886E-07 | 2.2253E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.1945475 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.48, -0.42, -0.23 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
