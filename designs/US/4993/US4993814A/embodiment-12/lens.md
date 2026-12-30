# Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.3

- lens: US4993814A/embodiment-12
- source: US4993814A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 29.4
- f_number: 3 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 12.3 to 29.4 mm at f/3 to 4.3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 12.3 | 3 | 29.546 | 0.01 | 13.25645 |
| 2 | 17 | 3.3 | 16.405 | 3.772 | 13.25573 |
| 3 | 29.4 | 4.3 | 1.9 | 13.696 | 13.2552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.161 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 12.021 | 4 | air |  |
| 3 | 417.183 | 1.6 | 1.713 | element 2 |
| 4 | 16.776 | 1.2 | air |  |
| 5 | 15.461 | 3.4 | 1.70055 | element 3 |
| 6 | 56.353 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 12.651 | 3.3 | 1.72 | element 4 |
| 9 | -31.755 | 2 | air |  |
| 10 | -14.065 | 3.8 | 1.7552 | element 5 |
| 11 | 12.675 | 1.2 | air |  |
| 12 | 28.273 | 3.9 | 1.781 | element 6 |
| 13 | -16.394 | d13 | air |  |
| 14 | infinity | 15.168 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.0492 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
