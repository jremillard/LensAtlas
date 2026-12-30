# Zoom lens for a film scanner or printer, 20 elements, magnification 0.86 to 0.54

- lens: US6304388B1/embodiment-3
- source: US6304388B1
- example: Embodiment 3 in text.md
- type: reproduction zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 218.61 to 282.51
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 20 elements
with spherical surfaces only. The focal length is 218.61 to 282.51 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 31.04 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 7 (the effective one at the image, in all positions).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | d14 | d20 | d31 | d41 | d46 |
|---|---|---|---|---|---|---|
| 1 | 218.61 | 5 | 1.2 | 51.721 | 11.605 | 10.00196 |
| 2 | 251.83 | 3.961 | 43.354 | 19.81 | 2.402 | 10.00022 |
| 3 | 282.51 | 2 | 65.927 | 1.5 | 0.1 | 10.00025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.5231 / 50.95 | plate |
| 2 | infinity | 46.78 | air |  |
| 3 | -49.574 | 4 | 1.61659 / 36.66 | element 1 |
| 4 | 853.898 | 10 | air |  |
| 5 | -657.67 | 8 | 1.618 / 63.39 | element 2 |
| 6 | -83.759 | 1 | air |  |
| 7 | 186 | 8 | 1.618 / 63.39 | element 3 |
| 8 | -186 | 0.6 | air |  |
| 9 | 70.475 | 7 | 1.618 / 63.39 | element 4 |
| 10 | 310.03 | 2.6 | air |  |
| 11 | 36.463 | 8 | 1.691 / 54.75 | element 5 |
| 12 | 77.721 | 4 | 1.66446 / 35.84 | element 6 |
| 13 | 26.289 | 45 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -140.995 | 1 | 1.75 / 25.14 | element 7 |
| 16 | 53.924 | 0.84 | air |  |
| 17 | -64.67 | 4.98 | 1.5927 / 35.45 | element 8 |
| 18 | -176.581 | 0.1 | air |  |
| 19 | 95.31 | 1.65 | 1.8335 / 21 | element 9 |
| 20 | -111.422 | d20 | air |  |
| 21 | 64.45 | 6.96 | 1.85 / 40.04 | element 10 |
| 22 | 265.592 | 9.94 | air |  |
| 23 | -103.838 | 13.83 | 1.48749 / 70.44 | element 11 |
| 24 | -83.461 | 0.18 | air |  |
| 25 | 281.508 | 3.41 | 1.80518 / 25.43 | element 12 |
| 26 | 50.971 | 2.39 | air |  |
| 27 | 71.811 | 17.97 | 1.4931 / 83.58 | element 13 |
| 28 | -38.068 | 1 | 1.74 / 31.72 | element 14 |
| 29 | 83.388 | 0.45 | air |  |
| 30 | 88.761 | 11.14 | 1.7985 / 22.6 | element 15 |
| 31 | -101.582 | d31 | air |  |
| 32 | 53.855 | 16.167 | 1.762 / 40.36 | element 16 |
| 33 | 65.763 | 0.54 | air |  |
| 34 | 62.394 | 20 | 1.834 / 37.05 | element 17 |
| 35 | -265.172 | 0.45 | air |  |
| 36 | -201.406 | 19.42 | 1.84666 / 23.82 | element 18 |
| 37 | 30.495 | 5.64 | air |  |
| 38 | 58.356 | 3.74 | 1.4931 / 83.58 | element 19 |
| 39 | 606.288 | 0.45 | air |  |
| 40 | 111.253 | 4.88 | 1.85026 / 32.15 | element 20 |
| 41 | -328.048 | d41 | air |  |
| 42 | infinity | 20 | 1.744 / 44.93 | plate |
| 43 | infinity | 2.4 | 1.5231 / 50.95 | plate |
| 44 | infinity | 0.5 | air |  |
| 45 | infinity | 0.8 | 1.5168 / 64.2 | plate |
| 46 | infinity | d46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2_f3 | focal length of surfaces 15 to 20 divided by that of 21 to 31 |  | -1.06 |  | 0.01 | printed | TABLE in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays 10.00 mm behind the last surface in all three positions, to 0.002 mm. This tests
  the whole table; one wrong digit would move it.
- The heading of this embodiment is lost in the text, and with it the printed magnifications. Object
  distance and F-number are those of the other two.
- The first two surfaces are the glass plate that holds the film, and the last ones a filter and the
  window of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
