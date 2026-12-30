# Zoom lens, 12 elements, 55 to 82.5 mm, f/2.95 to 2.5

- lens: US5914820A/embodiment-14
- source: US5914820A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55 to 82.5
- f_number: 2.95 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 55 to 82.5 mm at f/2.95 to 2.5. The table gives 3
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

| position | focal length | F-number | d6 | d11 | d22 |
|---|---|---|---|---|---|
| 1 | 82.5 | 2.95 | 2 | 23.612 | 12.65633 |
| 2 | 65 | 2.66 | 20.893 | 10.177 | 12.65556 |
| 3 | 55 | 2.5 | 37.086 | 2.5 | 12.65536 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1276.194 | 4 | 1.5168 / 64.2 | element 1 |
| 2 | 48.518 | 9 | air |  |
| 3 | -1827.252 | 4 | 1.5168 / 64.2 | element 2 |
| 4 | 252.429 | 1 | air |  |
| 5 | 59.903 | 6.5 | 1.80518 / 25.43 | element 3 |
| 6 | 83.14 | d6 | air |  |
| 7 | 142.301 | 6 | 1.6968 / 56.47 | element 4 |
| 8 | -125.949 | 0.5 | air |  |
| 9 | 143.769 | 9 | 1.6968 / 56.47 | element 5 |
| 10 | -47.833 | 3 | 1.7552 / 27.51 | element 6 |
| 11 | -643.803 | d11 | air |  |
| 12 | 33.1 | 8 | 1.84666 / 23.82 | element 7 |
| 13 | 33.554 | 8 | air |  |
| 14 | -146.016 | 4 | 1.6815 / 36.64 | element 8 |
| 15 | 43.148 | 15 | air |  |
| 16 | 493.14 | 4 | 1.80518 / 25.43 | element 9 |
| 17 | 85.96 | 15 | 1.6968 / 56.47 | element 10 |
| 18 | -71.017 | 0.5 | air |  |
| 19 | 93.48 | 12 | 1.6968 / 56.47 | element 11 |
| 20 | -271.857 | 5 | air |  |
| 21 | infinity | 40 | 1.5168 / 64.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the label and the minus sign of r11. With -643.803 all three focal lengths
  follow and the image stays in place.
- The last block is a prism that combines the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
