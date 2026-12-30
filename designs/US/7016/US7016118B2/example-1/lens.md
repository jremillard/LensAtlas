# Zoom projection lens, 30.8 to 36.9 mm

- lens: US7016118B2/example-1
- source: US7016118B2
- example: Numerical Example 1, in text.md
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
- Stop: 3.79 behind surface 15, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 | d13 | d15 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2300 | 7.41 | 8.9 | 0.7 | 7.58 | 0.65 | 1.9 | 26.72 |
| 2 | 2300 | 1.22 | 7.26 | 4.66 | 6.74 | 5.37 | 2.19 | 22.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.958 | 1.8 | 1.524 / 59.8 |  |
| 2 | 20 | 8.58 | air |  |
| 3 | -84.682 | 1.55 | 1.518 / 64.1 |  |
| 4 | 35.33 | 1.28 | air |  |
| 5 | 34.049 | 3.3 | 1.839 / 37.2 |  |
| 6 | 70.917 | d6 | air |  |
| 7 | 52.275 | 5.08 | 1.839 / 37.2 |  |
| 8 | -123.814 | 0.15 | air |  |
| 9 | 46.987 | 6.62 | 1.839 / 37.2 |  |
| 10 | -34.604 | 1.35 | 1.854 / 23.8 |  |
| 11 | 142.365 | d11 | air |  |
| 12 | 414.262 | 2.61 | 1.489 / 70.2 |  |
| 13 | -67.74 | d13 | air |  |
| 14 | 43.584 | 1 | 1.625 / 53.2 |  |
| 15 | 21.111 | d15 | air |  |
| 16 | -13.764 | 1.45 | 1.854 / 23.8 |  |
| 17 | 69.046 | 8 | 1.605 / 60.6 |  |
| 18 | -20.352 | 0.15 | air |  |
| 19 | 746.047 | 6.03 | 1.699 / 55.5 |  |
| 20 | -37.707 | d20 | air |  |
| 21 | 82.906 | 6.06 | 1.812 / 25.4 |  |
| 22 | -94.973 | 5 | air |  |
| 23 | infinity | 30.03 | 1.518 / 64.1 |  |
| 24 | infinity | 2.862857 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8 | mm | 0.1386 | printed | table header |
| f_2 | focal length | position 2 | 36.9 | mm | 0.1386 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.5 from the last surface to the panel. The image of the near screen lies a
  little further away; that of a far object is at the printed distance.
- The screen is 2.3 m from the first surface.
- Stop: the text says that a stop is between the fourth and the fifth group, without a distance.
  The middle of the space is taken. (Another sentence speaks of the stop in the third group.) It
  is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
