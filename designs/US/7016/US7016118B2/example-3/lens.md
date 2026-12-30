# Zoom projection lens, 30.9 to 37.8 mm

- lens: US7016118B2/example-3
- source: US7016118B2
- example: Numerical Example 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with liquid crystal panels. The table runs from the screen to the panel.
By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 3.95 behind surface 15, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 | d13 | d15 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2300 | 8.8 | 8.37 | 1.02 | 7.9 | 0.65 | 1.9 | 26.67 |
| 2 | 2300 | 1.16 | 7.57 | 4.11 | 7.02 | 6.88 | 2.18 | 22.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.696 | 1.8 | 1.585 / 59.4 |  |
| 2 | 20.444 | 8.07 | air |  |
| 3 | -115.739 | 1.6 | 1.524 / 59.8 |  |
| 4 | 41.495 | 0.47 | air |  |
| 5 | 32.645 | 3.41 | 1.839 / 37.2 |  |
| 6 | 67.728 | d6 | air |  |
| 7 | 49.413 | 4.79 | 1.839 / 37.2 |  |
| 8 | -195.99 | 0.15 | air |  |
| 9 | 46.529 | 6.23 | 1.839 / 37.2 |  |
| 10 | -38.652 | 1.5 | 1.854 / 23.8 |  |
| 11 | 109.615 | d11 | air |  |
| 12 | 85.494 | 2.74 | 1.489 / 70.2 |  |
| 13 | -110.816 | d13 | air |  |
| 14 | 50.986 | 1 | 1.518 / 64.1 |  |
| 15 | 19.862 | d15 | air |  |
| 16 | -13.668 | 1.35 | 1.854 / 23.8 |  |
| 17 | 83.143 | 8.16 | 1.605 / 60.6 |  |
| 18 | -20.398 | 0.15 | air |  |
| 19 | -2553.024 | 5.69 | 1.839 / 37.2 |  |
| 20 | -41.401 | d20 | air |  |
| 21 | 97.125 | 6.2 | 1.839 / 37.2 |  |
| 22 | -85.514 | 5 | air |  |
| 23 | infinity | 30.03 | 1.518 / 64.1 |  |
| 24 | infinity | 2.863972 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.13905 | printed | table header |
| f_2 | focal length | position 2 | 37.8 | mm | 0.13905 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.52 from the last surface to the panel. The image of the near screen lies a
  little further away; that of a far object is at the printed distance.
- The screen is 2.3 m from the first surface.
- Stop: the text says that a stop is between the fourth and the fifth group, without a distance.
  The middle of the space is taken. (Another sentence speaks of the stop in the third group.) It
  is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
