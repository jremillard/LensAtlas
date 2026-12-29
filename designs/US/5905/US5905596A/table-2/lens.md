# Telecentric projection lens for liquid crystal panels, f = 99.3 mm, F/3.87

- lens: US5905596A/table-2
- source: US5905596A
- example: Table II, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 3.87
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
- Entrance pupil diameter 25.66.
- Field: image heights up to 43.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 | d15 |
|---|---|---|---|
| 1 | 6450 | 6.613 | 57.983 |
| 2 | 2150 | 7.052 | 66.333 |
| 3 | 860 | 8.119 | 86.606 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.72 | 3.75 | 1.51633 / 64.1 |  |
| 2 | 31.346 | 17.395 | air |  |
| 3 | 42.314 | 3.75 | 1.51633 / 64.1 |  |
| 4 | 33.27 | 13.955 | air |  |
| 5 | 86.95 | 8.55 | 1.70154 / 41.2 |  |
| 6 | -86.95 | 9.225 | air |  |
| 7 | -65.785 | 9.8 | 1.70154 / 41.2 |  |
| 8 | -27.473 | 4 | 1.84666 / 23.8 |  |
| 9 | -40.656 | 27.69 | air |  |
| 10 | -34.543 | 3.75 | 1.84666 / 23.8 |  |
| 11 | -43.745 | d11 | air |  |
| 12 | -354.46 | 3.75 | 1.84666 / 23.8 |  |
| 13 | 101.56 | 10.29 | air |  |
| 14 | -145.22 | 7.65 | 1.62041 / 60.3 |  |
| 15 | -58.31 | d15 | air |  |
| 16 | 170.24 | 16 | 1.65844 / 50.9 |  |
| 17 | -224.46 | 9.135 | air |  |
| 18 | infinity | 63.715 | 1.51633 / 64.1 | prism block |
| 19 | infinity | 10.13275 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length, position 2 | 2 | 99.3 | mm | 0.4 | printed | text after Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length does not say for which screen distance it is. It fits the middle one,
  2.15 m.
- The image comes out 10.13, 10.09 and 9.98 mm behind the last surface for the three screen
  distances. The patent does not print this distance. The screen distance is counted from the first
  surface here.
- The patent gives the F-number 3.87 and an image size of 87 mm. The entrance pupil is the printed
  focal length divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
