# Zoom lens, 14 elements, 55 to 82.5 mm, f/3.02 to 2.5

- lens: US5914820A/embodiment-17
- source: US5914820A
- example: Embodiment 17 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55 to 82.5
- f_number: 3.02 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 55 to 82.5 mm at f/3.02 to 2.5. The table gives 3
positions.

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

| position | focal length | F-number | d6 | d12 | d26 |
|---|---|---|---|---|---|
| 1 | 82.5 | 3.02 | 3 | 23.6 | 7.68143 |
| 2 | 65 | 2.69 | 19.614 | 10.173 | 7.680838 |
| 3 | 55 | 2.5 | 33.855 | 2.5 | 7.680662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.467 | 4 | 1.618 / 63.39 | element 1 |
| 2 | 41.485 | 12.992 | air |  |
| 3 | 47.235 | 7 | 1.7552 / 27.51 | element 2 |
| 4 | 63.469 | 5.5 | air |  |
| 5 | 758.369 | 3 | 1.618 / 63.39 | element 3 |
| 6 | 150.096 | d6 | air |  |
| 7 | 70.851 | 5 | 1.618 / 63.39 | element 4 |
| 8 | -298.018 | 0.5 | air |  |
| 9 | 86.403 | 3 | 1.84666 / 23.82 | element 5 |
| 10 | 42.033 | 2 | air |  |
| 11 | 48.512 | 7 | 1.618 / 63.39 | element 6 |
| 12 | -197.716 | d12 | air |  |
| 13 | 35.555 | 8 | 1.80741 / 31.59 | element 7 |
| 14 | 126.223 | 3 | 1.8042 / 46.5 | element 8 |
| 15 | 30.845 | 12 | air |  |
| 16 | -77.498 | 4 | 1.721 / 33.4 | element 9 |
| 17 | 59.063 | 10 | air |  |
| 18 | 1235.208 | 4 | 1.80518 / 25.43 | element 10 |
| 19 | 93.25 | 12 | 1.6968 / 56.47 | element 11 |
| 20 | -72.649 | 0.5 | air |  |
| 21 | 87.408 | 12 | 1.618 / 63.39 | element 12 |
| 22 | -319.52 | 1 | air |  |
| 23 | 134.98 | 7 | 1.618 / 63.39 | element 13 |
| 24 | -2269.684 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 | element 14 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle value of d12 is printed as 0.173 and was read as 10.173: only then does the middle
  focal length follow and the image stays in place.
- The last block is a prism that combines the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
