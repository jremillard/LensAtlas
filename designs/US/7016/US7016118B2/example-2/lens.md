# Zoom projection lens, 37.0 to 47.9 mm

- lens: US7016118B2/example-2
- source: US7016118B2
- example: Numerical Example 2, in text.md
- type: zoom projection lens
- elements: 16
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
- Stop: 5.17 behind surface 16, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 | d14 | d16 | d21 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 2800 | 14.71 | 15.27 | 1.31 | 10.34 | 0.5 | 1.7 | 22.89 |
| 2 | 2800 | 1.46 | 15.87 | 2.87 | 13.21 | 8.73 | 1.99 | 18.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.21 | 2.1 | 1.615 / 58.7 |  |
| 2 | 31.189 | 8.92 | air |  |
| 3 | -91.293 | 1.9 | 1.489 / 70.2 |  |
| 4 | 90.529 | 0.71 | air |  |
| 5 | 63.301 | 3.35 | 1.839 / 37.2 |  |
| 6 | 179.144 | d6 | air |  |
| 7 | 167.261 | 5.25 | 1.839 / 42.7 |  |
| 8 | -89.855 | 0.15 | air |  |
| 9 | 58.151 | 4.41 | 1.839 / 37.2 |  |
| 10 | 569.021 | 1.18 | air |  |
| 11 | -174.04 | 1.65 | 1.854 / 23.9 |  |
| 12 | 636.179 | d12 | air |  |
| 13 | 35.715 | 4.75 | 1.699 / 55.5 |  |
| 14 | -112.024 | d14 | air |  |
| 15 | 903.306 | 1.15 | 1.768 / 26.5 |  |
| 16 | 22.234 | d16 | air |  |
| 17 | -16.99 | 1.5 | 1.812 / 25.4 |  |
| 18 | 103.311 | 8.91 | 1.661 / 50.9 |  |
| 19 | -25.64 | 0.15 | air |  |
| 20 | -325.58 | 5.49 | 1.661 / 50.9 |  |
| 21 | -41.802 | d21 | air |  |
| 22 | 82.451 | 6.37 | 1.768 / 26.5 |  |
| 23 | -103.161 | 4.8 | air |  |
| 24 | infinity | 30 | 1.518 / 64.1 |  |
| 25 | infinity | 0 | air |  |
| 26 | infinity | 0.7 | 1.763 / 55.0 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 0.4 | 1.502 / 65.0 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 2.3 | 1.492 / 65.0 |  |
| 31 | infinity | 7.8745 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37 | mm | 0.1665 | printed | table header |
| f_2 | focal length | position 2 | 47.9 | mm | 0.1665 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen is 2.8 m from the first surface.
- Stop: the text says that a stop is between the fourth and the fifth group, without a distance.
  The middle of the space is taken. (Another sentence speaks of the stop in the third group.) It
  is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
