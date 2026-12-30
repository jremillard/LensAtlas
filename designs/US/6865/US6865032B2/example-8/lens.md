# Zoom viewfinder with real image and prisms, for a camera, example 8

- lens: US6865032B2/example-8
- source: US6865032B2
- example: Example 8 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.6 to 14.2
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.33 to 0.666. The table gives 3 positions.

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
| 1 | 0.32996 | 28.6 | 11.94215 | 2.75774 | 1.00012 |
| 2 | 0.46725 | 20.1 | 8.22243 | 4.5018 | 2.97577 |
| 3 | 0.66603 | 14.2 | 5.05671 | 3.25951 | 7.38378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.5066 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 5.9667 | d2 | air |  |
| 3 | 8.5741 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -15.8709 | d4 | air |  |
| 5 | -15.934 | 1.4 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -7.3368 | d6 | air | asphere |
| 7 | -67.4015 | 16.5 | 1.52542 / 55.78 | element 4, asphere |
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
| 1 | 5.5 | 8.3624E-04 | -3.8635E-05 | 1.475E-06 | -3.0734E-08 |
| 3 | -0.2549 | -3.402E-04 | 1.793E-05 | -3.1843E-06 | 1.5415E-07 |
| 5 | 3.1601 | -2.4776E-03 | 8.8365E-05 | -2.5721E-05 | 1.2074E-06 |
| 6 | -0.4288 | -2.0889E-03 | 8.1637E-05 | -1.8258E-05 | 7.7077E-07 |
| 7 | 31.474 | -4.0835E-04 | -5.1169E-05 | 8.1818E-06 | -3.8434E-07 |
| 12 | 0 | -1.2911E-04 | 2.9236E-06 | -1.2886E-07 | 2.2253E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 2.015228 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.46, -0.43, -0.35 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
