# Zoom viewfinder with real image and prisms, for a camera, example 9

- lens: US6865032B2/example-9
- source: US6865032B2
- example: Example 9 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.2 to 7
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 7 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.396 to 1.35. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.39598 | 25.2 | 12.9825 | 1.68884 | 1.26666 |
| 2 | 0.72939 | 13.1 | 5.92446 | 6.45319 | 3.56035 |
| 3 | 1.34706 | 7 | 0.89388 | 0.46255 | 14.58157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.77 | 0.85 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 12.2 | d2 | air |  |
| 3 | 8.9 | 2.08 | 1.49236 / 57.86 | element 2, asphere |
| 4 | -15.75 | d4 | air |  |
| 5 | -44.59 | 1.15 | 1.49236 / 57.86 | element 3, asphere |
| 6 | -12.54 | d6 | air | asphere |
| 7 | -45.84 | 10 | 1.52542 / 55.78 | element 4, asphere |
| 8 | infinity | 6.2544 | air |  |
| 9 | infinity | 0.15 | air |  |
| 10 | 10.95 | 26.5585 | 1.52542 / 55.78 | element 5 |
| 11 | infinity | 1.52 | air |  |
| 12 | 13.4 | 2.28 | 1.49236 / 57.86 | element 6, asphere |
| 13 | -33.41 | 1.701 | air |  |
| 14 | infinity | 1.2 | 1.49236 / 57.86 | element 7 |
| 15 | infinity | 14.113 | air |  |
| 16 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.3834E-04 | -5.2244E-05 | 5.7692E-06 | -2.9732E-07 |
| 3 | 0 | -4.0189E-04 | -1.7989E-05 | 2.7619E-06 | -1.2641E-07 |
| 5 | 0 | -1.4866E-03 | 1.7318E-04 | -2.4782E-05 | 1.1313E-06 |
| 6 | 0 | -1.1554E-03 | 1.2023E-04 | -1.7349E-05 | 7.767E-07 |
| 7 | 0 | -1.7348E-04 | -5.8968E-05 | 1.43E-05 | -1.046E-06 |
| 12 | 0.3323 | -1.6595E-04 | 3.1074E-06 | -1.3513E-07 | 2.6337E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.3933222 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.35, -0.35, -0.2 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
