# Zoom lens, 6 elements, 15.3 to 29.6 mm, f/2.86 to 3.97

- lens: US4993814A/embodiment-4
- source: US4993814A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 29.6
- f_number: 2.86 to 3.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 15.3 to 29.6 mm at f/2.86 to 3.97. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 15.3 | 2.86 | 21.282 | 0.01 | 13.31537 |
| 2 | 19 | 3.15 | 13.953 | 2.65 | 13.31494 |
| 3 | 29.6 | 3.97 | 3.1 | 10.213 | 13.31375 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.829 | 1.6 | 1.7725 / 49.77 | element 1 |
| 2 | 10.915 | 2.7 | air |  |
| 3 | 11.998 | 2.8 | 1.80518 / 25.43 | element 2 |
| 4 | 15.886 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.465 | 3.4 | 1.781 / 44.55 | element 3 |
| 7 | -29.214 | 1.9 | air |  |
| 8 | -13.565 | 3.3 | 1.7552 / 27.51 | element 4 |
| 9 | 13.249 | 1.3 | air |  |
| 10 | 30.897 | 3.6 | 1.7725 / 49.77 | element 5 |
| 11 | -16.004 | d11 | air |  |
| 12 | infinity | 15.168 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 29.6 | mm | 0.118 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
