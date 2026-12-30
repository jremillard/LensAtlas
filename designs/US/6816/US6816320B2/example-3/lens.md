# Zoom projection lens, 17.2 to 20.4 mm

- lens: US6816320B2/example-3
- source: US6816320B2
- example: Numerical Example 3, in text.md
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
| 1 | 1700 | 2.37 | 9.92 | 21.78 | 0.55 | 1.84 | 35.28 |
| 2 | 1700 | 1.96 | 0.55 | 24.68 | 7.43 | 2.04 | 30.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.822 | 1.65 | 1.705 / 41.2 |  |
| 2 | 20.338 | 0.05 | 1.526 / 51.4 |  |
| 3 | 17.00102 | 13.9 | air | asphere |
| 4 | -47.727 | 1.5 | 1.605 / 60.6 |  |
| 5 | 42.13 | 4.22 | air |  |
| 6 | -24464.713 | 2.45 | 1.839 / 37.2 |  |
| 7 | -144.72 | d7 | air |  |
| 8 | 75.215 | 3.72 | 1.839 / 37.2 |  |
| 9 | -145.29 | d9 | air |  |
| 10 | 33.852 | 3.77 | 1.735 / 40.5 |  |
| 11 | 431.918 | d11 | air |  |
| 12 | -22.539 | 1.25 | 1.854 / 23.8 |  |
| 13 | 32.138 | 7.93 | 1.489 / 70.2 |  |
| 14 | -31.47 | 0.2 | air |  |
| 15 | 170.672 | 6.68 | 1.591 / 61.1 |  |
| 16 | -26.482 | 0.05 | 1.526 / 51.4 |  |
| 17 | -27.63194 | d17 | air | asphere |
| 18 | 43.286 | 5.01 | 1.727 / 38.0 |  |
| 19 | -230.165 | 5 | air |  |
| 20 | infinity | 29.2 | 1.518 / 64.1 |  |
| 21 | infinity | 4.517786 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.6497 | 6.834E-07 | -4.593E-08 | 2.774E-10 | -9.143E-13 | 1.046E-15 |
| 17 | -0.4413 | 1.169E-06 | 2.261E-09 | -1.199E-11 | -6.98E-14 | 3.333E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.2 | mm | 0.0774 | printed | table header |
| f_2 | focal length | position 2 | 20.4 | mm | 0.0774 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen is 1.7 m from the first surface.
- Stop: the text says that the aperture stop moves along with the third group; its place is only
  drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
