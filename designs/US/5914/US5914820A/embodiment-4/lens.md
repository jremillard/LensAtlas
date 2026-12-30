# Zoom lens, 14 elements, 48.3 to 72.4 mm, f/2.5 to 2.97

- lens: US5914820A/embodiment-4
- source: US5914820A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.3 to 72.4
- f_number: 2.5 to 2.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 48.3 to 72.4 mm at f/2.5 to 2.97. The table gives 3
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

| position | focal length | F-number | d6 | d11 | d16 | d25 |
|---|---|---|---|---|---|---|
| 1 | 72.4 | 2.97 | 3 | 24.092 | 9 | 12.778 |
| 2 | 59 | 2.67 | 15.828 | 12.158 | 16 | 12.7783 |
| 3 | 48.3 | 2.5 | 31.192 | 2.5 | 21 | 12.77833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.986 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 42.455 | 10 | air |  |
| 3 | -523.335 | 2.5 | 1.67 / 57.07 | element 2 |
| 4 | 79.258 | 0.1 | air |  |
| 5 | 57.536 | 8 | 1.65446 / 33.86 | element 3 |
| 6 | 743.937 | d6 | air |  |
| 7 | 143.997 | 6 | 1.62041 / 60.29 | element 4 |
| 8 | -98.339 | 0.1 | air |  |
| 9 | 78.103 | 6 | 1.67 / 57.07 | element 5 |
| 10 | -86.259 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | 475.767 | d11 | air |  |
| 12 | 39.05 | 7 | 1.71736 / 29.42 | element 7 |
| 13 | -93.977 | 2 | 1.61293 / 36.96 | element 8 |
| 14 | 36.2 | 7 | air |  |
| 15 | -94.05 | 3 | 1.70055 / 30.11 | element 9 |
| 16 | 48.54 | d16 | air |  |
| 17 | -251.136 | 3 | 1.80518 / 25.43 | element 10 |
| 18 | 177.78 | 11 | 1.62041 / 60.29 | element 11 |
| 19 | -52.396 | 0.1 | air |  |
| 20 | 124.493 | 7 | 1.62041 / 60.29 | element 12 |
| 21 | -312.736 | 0.1 | air |  |
| 22 | 66.549 | 6 | 1.62041 / 60.29 | element 13 |
| 23 | 187.422 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 | element 14 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the labels and the minus signs of r15 and r19. With -94.05 and -52.396 all three
  focal lengths follow and the image stays in place.
- The last block is a prism that combines the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
