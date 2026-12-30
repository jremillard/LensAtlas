# Zoom projection lens, 28.2 to 34.5 mm

- lens: US7016118B2/example-5
- source: US7016118B2
- example: Numerical Example 5, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with liquid crystal panels and an aspheric layer. The table runs from the
screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 3.645 behind surface 15, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 | d13 | d15 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2100 | 9.05 | 9.08 | 0.77 | 7.29 | 0.65 | 1.9 | 28.83 |
| 2 | 2100 | 1.14 | 9.33 | 3.56 | 6.42 | 6.4 | 2.14 | 24.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.666 | 1.8 | 1.585 / 59.4 |  |
| 2 | 19.90842 | 8.65 | air | asphere |
| 3 | -119.715 | 1.6 | 1.524 / 59.8 |  |
| 4 | 38.654 | 0.9 | air |  |
| 5 | 34.461 | 3.71 | 1.839 / 37.2 |  |
| 6 | 92.514 | d6 | air |  |
| 7 | 53.338 | 4.38 | 1.839 / 37.2 |  |
| 8 | -360.527 | 0.15 | air |  |
| 9 | 53.074 | 6.2 | 1.839 / 37.2 |  |
| 10 | -37.461 | 1.5 | 1.854 / 23.8 |  |
| 11 | 289.836 | d11 | air |  |
| 12 | -861.091 | 2.55 | 1.489 / 70.2 |  |
| 13 | -54.636 | d13 | air |  |
| 14 | 48.701 | 1 | 1.518 / 64.1 |  |
| 15 | 21.221 | d15 | air |  |
| 16 | -14.003 | 1.35 | 1.854 / 23.8 |  |
| 17 | 77.765 | 7.74 | 1.605 / 60.6 |  |
| 18 | -19.904 | 0.15 | air |  |
| 19 | -677.154 | 5 | 1.839 / 37.2 |  |
| 20 | -42.833 | d20 | air |  |
| 21 | 89.967 | 6.35 | 1.839 / 37.2 |  |
| 22 | -76.622 | 5 | air |  |
| 23 | infinity | 30.03 | 1.518 / 64.1 |  |
| 24 | infinity | 2.829171 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1303 | 1.148E-06 | -7.51E-09 | 2.845E-11 | -3.198E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.2 | mm | 0.1269 | printed | table header |
| f_2 | focal length | position 2 | 34.5 | mm | 0.1269 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.52 from the last surface to the panel. The image of the near screen lies a
  little further away; that of a far object is at the printed distance.
- The screen is 2.1 m from the first surface.
- Stop: the text says that a stop is between the fourth and the fifth group, without a distance.
  The middle of the space is taken. (Another sentence speaks of the stop in the third group.) It
  is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
