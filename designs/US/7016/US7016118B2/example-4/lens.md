# Zoom projection lens, 30.8 to 37.0 mm

- lens: US7016118B2/example-4
- source: US7016118B2
- example: Numerical Example 4, in text.md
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
- Stop: 3.875 behind surface 15, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 | d13 | d15 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2300 | 6.99 | 6.18 | 0.7 | 7.75 | 0.65 | 1.9 | 26.75 |
| 2 | 2300 | 1.24 | 4.35 | 5.47 | 6.95 | 4.25 | 2.21 | 22.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.422 | 1.8 | 1.585 / 59.4 |  |
| 2 | 20.305 | 8.33 | air |  |
| 3 | -85.679 | 1.55 | 1.489 / 70.2 |  |
| 4 | 34.782 | 0.7 | air |  |
| 5 | 32.941 | 3.21 | 1.839 / 37.2 |  |
| 6 | 63.214 | d6 | air |  |
| 7 | 46.808 | 5.39 | 1.839 / 37.2 |  |
| 8 | -125.458 | 4.06 | air |  |
| 9 | 40.829 | 6.45 | 1.839 / 37.2 |  |
| 10 | -30.728 | 1.35 | 1.854 / 23.8 |  |
| 11 | 95.5 | d11 | air |  |
| 12 | 351.139 | 2.6 | 1.489 / 70.2 |  |
| 13 | -73.84 | d13 | air |  |
| 14 | 37.539 | 1 | 1.620 / 49.8 |  |
| 15 | 20.131 | d15 | air |  |
| 16 | -13.771 | 1.45 | 1.854 / 23.8 |  |
| 17 | 71.642 | 8.08 | 1.605 / 60.6 |  |
| 18 | -20.612 | 0.15 | air |  |
| 19 | -348.059 | 5.52 | 1.699 / 55.5 |  |
| 20 | -37.013 | d20 | air |  |
| 21 | 76.357 | 6.43 | 1.812 / 25.4 |  |
| 22 | -82.064 | 5 | air |  |
| 23 | infinity | 30.03 | 1.518 / 64.1 |  |
| 24 | infinity | 2.837147 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8 | mm | 0.1386 | printed | table header |
| f_2 | focal length | position 2 | 37 | mm | 0.1386 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.48 from the last surface to the panel. The image of the near screen lies a
  little further away; that of a far object is at the printed distance.
- The screen is 2.3 m from the first surface.
- Stop: the text says that a stop is between the fourth and the fifth group, without a distance.
  The middle of the space is taken. (Another sentence speaks of the stop in the third group.) It
  is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
