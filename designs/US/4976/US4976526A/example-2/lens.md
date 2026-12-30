# Zoom lens, 24 elements, 9.3 to 118 mm, f/1.6 to 1.7

- lens: US4976526A/example-2
- source: US4976526A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.3 to 118
- f_number: 1.6 to 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Performance correcting optical assembly for
photographic lens for television". It has 24 elements with spherical surfaces only. The focal length
is 9.3 to 118 mm at f/1.6 to 1.7. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 | d18 | d40 |
|---|---|---|---|---|---|---|
| 1 | 9.3 | 1.6 | 0.6 | 44.39 | 5.24 | 3.767023 |
| 2 | 118 | 1.7 | 44.14 | 2.71 | 3.38 | 3.753855 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2337.7 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 107.51 | 3.84 | air |  |
| 3 | 330.35 | 8.4 | 1.43387 / 95.1 | element 2 |
| 4 | -123.7 | 0.15 | air |  |
| 5 | 181.98 | 8.36 | 1.497 / 81.6 | element 3 |
| 6 | -158.76 | 0.15 | air |  |
| 7 | 52.34 | 10.76 | 1.6968 / 55.5 | element 4 |
| 8 | 237.88 | d8 | air |  |
| 9 | 61.1 | 1 | 1.883 / 40.8 | element 5 |
| 10 | 18.77 | 3.8 | air |  |
| 11 | -63.98 | 0.8 | 1.804 / 46.6 | element 6 |
| 12 | 82.33 | 3.76 | air |  |
| 13 | -16.14 | 0.8 | 1.7725 / 49.6 | element 7 |
| 14 | 307.48 | 3.2 | 1.92286 / 21.3 | element 8 |
| 15 | -28.88 | d15 | air |  |
| 16 | -26.2 | 0.9 | 1.7725 / 49.6 | element 9 |
| 17 | 29.28 | 3.7 | 1.80518 / 25.4 | element 10 |
| 18 | -786.13 | d18 | air |  |
| 19 | -160.22 | 3.88 | 1.58144 / 40.7 | element 11 |
| 20 | -35.7 | 0.15 | air |  |
| 21 | 82 | 10.11 | 1.56732 / 42.8 | element 12 |
| 22 | -21.9 | 1.2 | 1.883 / 40.8 | element 13 |
| 23 | -73.59 | 14.87 | air |  |
| 24 | 65.4 | 9.55 | 1.51112 / 60.5 | element 14 |
| 25 | -57.48 | 0.15 | air |  |
| 26 | -1739.44 | 1.2 | 1.883 / 40.8 | element 15 |
| 27 | 37.25 | 10.97 | 1.50048 / 65.9 | element 16 |
| 28 | -64.96 | 0.15 | air |  |
| 29 | 10851 | 1.2 | 1.834 / 37.2 | element 17 |
| 30 | 32.11 | 9.89 | 1.48749 / 70.2 | element 18 |
| 31 | -87.01 | 0.15 | air |  |
| 32 | 38.76 | 9.25 | 1.48749 / 70.2 | element 19 |
| 33 | -121 | 5 | air |  |
| 34 | 3000 | 1.5 | 1.48749 / 70.2 | element 20 |
| 35 | 24.3 | 5 | 1.72825 / 28.5 | element 21 |
| 36 | 22 | 8.5 | 1.48749 / 70.2 | element 22 |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 30 | 1.60342 / 38 | element 23 |
| 39 | infinity | 20 | 1.51633 / 64.1 | element 24 |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.0372 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 118 | mm | 0.472 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints R33 = 121.00 mm. It is -121.00 mm: only so the printed focal lengths follow (0.5
  %), as printed they come out 1.86 times too long.
- The text prints N10 = 1.92286 (ν 21.3) in this example and 1.80518 (ν 25.4) in Example 3, for the
  same zoom lens. With 1.80518 the image stays in place while zooming, so it is used here.
- Surfaces 1 to 33 and the spaces are those of Example 1, as the patent says.
- The table was read by an AI from the text of the patent and traced before it was taken.
