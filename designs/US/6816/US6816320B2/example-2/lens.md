# Zoom projection lens, 19.2 to 22.9 mm

- lens: US6816320B2/example-2
- source: US6816320B2
- example: Numerical Example 2, in text.md
- type: zoom projection lens
- elements: 11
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

| position | object distance | d7 | d9 | d11 | d16 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 1900 | 2.06 | 10.63 | 25.65 | 0.55 | 1.84 | 32.33 |
| 2 | 1900 | 1.95 | 0.55 | 28.92 | 7.47 | 2.05 | 27.97 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.383 | 1.65 | 1.705 / 41.2 |  |
| 2 | 19.914 | 0.05 | 1.526 / 51.4 |  |
| 3 | 17.00102 | 12.21 | air | asphere |
| 4 | -46.696 | 1.5 | 1.605 / 60.6 |  |
| 5 | 59 | 3.15 | air |  |
| 6 | -117.243 | 2.63 | 1.839 / 37.2 |  |
| 7 | -64.042 | d7 | air |  |
| 8 | 69.656 | 3.95 | 1.839 / 37.2 |  |
| 9 | -223.405 | d9 | air |  |
| 10 | 37.955 | 3.86 | 1.776 / 49.6 |  |
| 11 | 6991.75 | d11 | air |  |
| 12 | -21.065 | 1.25 | 1.854 / 23.8 |  |
| 13 | 39.72 | 8.95 | 1.489 / 70.2 |  |
| 14 | -22.356 | 0.2 | air |  |
| 15 | 339.726 | 4.07 | 1.661 / 50.9 |  |
| 16 | -42.429 | d16 | air |  |
| 17 | 42.559 | 4.61 | 1.727 / 38.0 |  |
| 18 | -201.557 | 5 | air |  |
| 19 | infinity | 29.2 | 1.518 / 64.1 |  |
| 20 | infinity | 4.542154 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.6245 | 1.563E-06 | -4.654E-08 | 3.006E-10 | -1.062E-12 | 1.378E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.2 | mm | 0.0864 | printed | table header |
| f_2 | focal length | position 2 | 22.9 | mm | 0.0864 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen is 1.9 m from the first surface.
- Stop: the text says that the aperture stop moves along with the third group; its place is only
  drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
