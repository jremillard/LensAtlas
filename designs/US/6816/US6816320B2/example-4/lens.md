# Zoom projection lens, 14.9 to 17.7 mm

- lens: US6816320B2/example-4
- source: US6816320B2
- example: Numerical Example 4, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for projectors with liquid crystal panels and an aspheric layer. The table runs
from the screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d9 | d11 | d17 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 1500 | 2.28 | 10.54 | 18.89 | 0.55 | 1.84 | 39.16 |
| 2 | 1500 | 1.97 | 1.7 | 21.27 | 7.3 | 2.06 | 34.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.044 | 1.65 | 1.705 / 41.2 |  |
| 2 | 19.103 | 0.05 | 1.526 / 51.4 |  |
| 3 | 15.49907 | 22.75 | air | asphere |
| 4 | -33.331 | 1.5 | 1.605 / 60.6 |  |
| 5 | 42.393 | 3.04 | air |  |
| 6 | 115.344 | 2.43 | 1.766 / 40.1 |  |
| 7 | -1099.749 | d7 | air |  |
| 8 | 136.432 | 3.14 | 1.839 / 37.2 |  |
| 9 | -71.027 | d9 | air |  |
| 10 | 33.681 | 3.53 | 1.735 / 40.5 |  |
| 11 | 1322.136 | d11 | air |  |
| 12 | -25.827 | 1.25 | 1.826 / 29.7 |  |
| 13 | 23.164 | 6.7 | 1.498 / 81.5 |  |
| 14 | -31.41 | 0.15 | air |  |
| 15 | 111.567 | 6.1 | 1.498 / 81.5 |  |
| 16 | -23.3034 | 0.05 | 1.526 / 51.4 |  |
| 17 | -24.67308 | d17 | air | asphere |
| 18 | 37.812 | 4.46 | 1.673 / 47.2 |  |
| 19 | -846.872 | 5 | air |  |
| 20 | infinity | 29.2 | 1.518 / 64.1 |  |
| 21 | infinity | 4.505871 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.681 | 4.419E-06 | -4.335E-08 | 2.465E-10 | -7.187E-13 | 5.847E-16 |
| 17 | -0.2775 | -2.809E-07 | -6.822E-09 | -4.69E-11 | 5.243E-14 | -5.34E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.06705 | printed | table header |
| f_2 | focal length | position 2 | 17.7 | mm | 0.06705 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen is 1.5 m from the first surface.
- Stop: the text says that the aperture stop moves along with the third group; its place is only
  drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
