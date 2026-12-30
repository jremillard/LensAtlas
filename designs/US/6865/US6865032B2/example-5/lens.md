# Zoom viewfinder with real image and prisms, for a camera, example 5

- lens: US6865032B2/example-5
- source: US6865032B2
- example: Example 5 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 38.2 to 9.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Corporation from the patent "Real image type finder optical system, and
imaging system comprising the same". It has 6 elements, 6 of the surfaces are aspheric. The angular
magnification is 0.255 to 0.974. The table gives 3 positions.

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
| 1 | 0.25504 | 38.2 | 15.10351 | 1.23768 | 0.3575 |
| 2 | 0.49763 | 18.8 | 7.46069 | 5.5846 | 3.65271 |
| 3 | 0.97382 | 9.6 | 2.63052 | 0.95501 | 13.11247 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.1379 | 0.9 | 1.58423 / 30.49 | element 1, asphere |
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
| 1 | 0.1988 | 7.0888E-04 | -1.641E-05 | -6.4433E-07 | 3.1423E-08 |
| 3 | 0.0091 | -5.107E-04 | 1.7524E-05 | -3.551E-06 | 1.5401E-07 |
| 5 | -0.5258 | -3.2334E-03 | -4.0837E-05 | -1.569E-06 | -1.3981E-06 |
| 6 | -0.0316 | -1.9865E-03 | 4.9861E-05 | -1.1975E-05 | -9.6281E-08 |
| 7 | 0.4505 | -1.5732E-04 | -1.2843E-04 | 2.45E-05 | -1.6615E-06 |
| 12 | 0.2635 | -1.5685E-04 | 2.5202E-06 | -8.7359E-08 | 1.5559E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length of the objective, surfaces 1 to 8, position 3 divided by position 1 |  | 3.7994404 |  | 0.01 | printed | condition (11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick blocks are the prisms that turn the image, unfolded. The plane surface between them
  carries the frame seen in the finder.
- With the printed numbers the light leaves with -0.48, -0.42, -0.19 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
