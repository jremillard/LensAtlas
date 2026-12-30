# Zoom lens for a projector, 13 elements, 40 to 29 mm

- lens: US6606201B1/embodiment-1
- source: US6606201B1
- example: Embodiment 1 in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 40
- f_number: 1.89 to 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 29 to 40 mm at f/1.89 to 1.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 | d26 |
|---|---|---|---|---|---|---|
| 1 | 40 | 1.89 | 4.19 | 0.722 | 22.788 | 6.998061 |
| 2 | 35 | not given | 7.695 | 6.981 | 13.023 | 6.998542 |
| 3 | 29 | 1.5 | 13.94 | 13.459 | 0.3 | 6.998962 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.184 | 2.5 | 1.62041 / 60.34 | element 1 |
| 2 | 34.818 | 12.068 | air |  |
| 3 | -75.764 | 2.5 | 1.618 / 63.39 | element 2 |
| 4 | 130.766 | d4 | air |  |
| 5 | -157.615 | 3.809 | 1.717 / 47.86 | element 3 |
| 6 | -59.242 | 13.588 | air |  |
| 7 | 86.24 | 4.273 | 1.68893 / 31.16 | element 4 |
| 8 | -380.754 | d8 | air |  |
| 9 | 116.886 | 3.663 | 1.744 / 44.93 | element 5 |
| 10 | -361 | 2.669 | air |  |
| 11 | -118.455 | 2.5 | 1.7552 / 27.51 | element 6 |
| 12 | 77.083 | 5.433 | 1.62041 / 60.34 | element 7 |
| 13 | -67.283 | d13 | air |  |
| 14 | 25.61 | 6.362 | 1.717 / 47.86 | element 8 |
| 15 | 45.578 | 2.886 | 1.61293 / 36.96 | element 9 |
| 16 | 19.824 | 10.794 | air |  |
| 17 | -30.59 | 2.5 | 1.80518 / 25.43 | element 10 |
| 18 | 109.876 | 4.467 | air |  |
| 19 | -117.806 | 4.644 | 1.62041 / 60.29 | element 11 |
| 20 | -34.935 | 0.3 | air |  |
| 21 | 208.662 | 5.472 | 1.713 / 53.93 | element 12 |
| 22 | -62.599 | 0.3 | air |  |
| 23 | 55.861 | 6.574 | 1.717 / 47.86 | element 13 |
| 24 | -447.98 | 2 | air |  |
| 25 | infinity | 28 | 1.5168 / 64.2 | prism of the projector |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 29 | mm | 0.116 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is calculated from the screen to the display panel. The patent prints the F-number for
  the two ends only.
- The table marks no stop for this embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
