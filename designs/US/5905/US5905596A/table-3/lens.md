# Telecentric projection lens for liquid crystal panels, f = 100.3 mm, F/3.8

- lens: US5905596A/table-3
- source: US5905596A
- example: Table III, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video projector with liquid crystal panels, by Fuji Photo Optical. It is telecentric on
the side of the panels: the chief rays arrive there straight, so the color prism between lens and
panels works the same for the whole picture. Two groups of lenses move together to focus on screens
between 0.86 m and 6.45 m. The table runs from the screen to the panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 26.39.
- Field: image heights up to 43.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d13 | d17 |
|---|---|---|---|
| 1 | 6450 | 36.579 | 46.249 |
| 2 | 2150 | 38.619 | 50.173 |
| 3 | 860 | 43.347 | 59.266 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.727 | 6 | 1.48749 / 70.2 |  |
| 2 | 30.261 | 19.962 | air |  |
| 3 | 1306.9 | 6 | 1.48749 / 70.2 |  |
| 4 | 53.512 | 4.168 | air |  |
| 5 | 268.04 | 4.782 | 1.80518 / 25.4 |  |
| 6 | -140.67 | 21.328 | air |  |
| 7 | -9366.4 | 9.613 | 1.67003 / 47.3 |  |
| 8 | -46.582 | 0.795 | air |  |
| 9 | -60.534 | 2.75 | 1.68893 / 31.1 |  |
| 10 | 79.523 | 11.38 | 1.62041 / 60.3 |  |
| 11 | -67.404 | 0.5 | air |  |
| 12 | 52.593 | 10 | 1.80518 / 25.4 |  |
| 13 | 47.367 | d13 | air |  |
| 14 | -494.1 | 4 | 1.80514 / 25.4 |  |
| 15 | 95.26 | 6.618 | air |  |
| 16 | -341.97 | 5.802 | 1.62041 / 60.3 |  |
| 17 | -93.753 | d17 | air |  |
| 18 | 171.38 | 16.294 | 1.72342 / 38.0 |  |
| 19 | -211.78 | 9.25 | air |  |
| 20 | infinity | 63.715 | 1.51633 / 64.1 | prism block |
| 21 | infinity | 6.539797 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length, position 2 | 2 | 100.3 | mm | 1.29 | printed | text after Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length does not say for which screen distance it is. It fits the middle one,
  2.15 m.
- The image comes out 6.54, 6.40 and 6.10 mm behind the last surface for the three screen distances.
  The patent does not print this distance. The screen distance is counted from the first surface
  here.
- The patent gives the F-number 3.8 and an image size of 87 mm. The entrance pupil is the printed
  focal length divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
