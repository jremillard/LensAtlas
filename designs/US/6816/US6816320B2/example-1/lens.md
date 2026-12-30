# Zoom projection lens, 21.9 to 26.0 mm

- lens: US6816320B2/example-1
- source: US6816320B2
- example: Numerical Example 1, in text.md
- type: zoom projection lens
- elements: 13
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

| position | object distance | d7 | d9 | d11 | d19 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 2100 | 2.34 | 10.83 | 22.03 | 0.55 | 1.6 | 29.05 |
| 2 | 2100 | 1.93 | 0.55 | 23.98 | 9.3 | 1.77 | 25.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.512 | 1.65 | 1.705 / 41.2 |  |
| 2 | 19.804 | 0.05 | 1.526 / 51.4 |  |
| 3 | 17.00102 | 10.59 | air | asphere |
| 4 | -29.44 | 1.5 | 1.605 / 60.6 |  |
| 5 | 267.824 | 0.94 | air |  |
| 6 | -218.285 | 3.74 | 1.839 / 37.2 |  |
| 7 | -47.624 | d7 | air |  |
| 8 | 71.04 | 3.49 | 1.810 / 40.9 |  |
| 9 | -336.75 | d9 | air |  |
| 10 | 38.913 | 5.16 | 1.625 / 53.2 |  |
| 11 | -192.889 | d11 | air |  |
| 12 | -36.254 | 1 | 1.839 / 37.2 |  |
| 13 | -65.805 | 3.38 | air |  |
| 14 | -21.625 | 1.25 | 1.812 / 25.4 |  |
| 15 | 499.75 | 0.15 | air |  |
| 16 | 48.671 | 9.27 | 1.489 / 70.2 |  |
| 17 | -24.239 | 0.15 | air |  |
| 18 | 515.19835 | 4.58 | 1.532 / 55.5 | asphere |
| 19 | -41.80602 | d19 | air | asphere |
| 20 | 59.309 | 4.33 | 1.661 / 50.9 |  |
| 21 | -192.852 | 1.45 | air |  |
| 22 | infinity | 41.5 | 1.625 / 58.2 |  |
| 23 | infinity | 2.6 | 1.518 / 64.1 |  |
| 24 | infinity | 6.612946 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8094 | -3.47E-06 | 4.374E-09 | -4.127E-11 | 1.016E-13 | -1.261E-17 |
| 18 | -1800 | -6.56E-06 | -1.646E-08 | -9.565E-12 | -5.385E-14 | 6.152E-16 |
| 19 | -0.7891 | 2.95E-06 | -2.533E-09 | 1.13E-11 | -7.88E-14 | 7.862E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.9 | mm | 0.09855 | printed | table header |
| f_2 | focal length | position 2 | 26 | mm | 0.09855 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen is 2.1 m from the first surface.
- Stop: the text says that the aperture stop moves along with the third group; its place is only
  drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
