# Zoom lens, 10 elements, 9.2 to 17.8 mm, f/1.63

- lens: US5009491A/embodiment-3
- source: US5009491A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 17.8
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 9.2 to 17.8 mm at f/1.63. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 9.2 | 1.63 | 18.468 | 1.418 | 0.09733294 |
| 2 | 13 | not given | 8.989 | 6.315 | 0.09741656 |
| 3 | 17.8 | 1.63 | 2.8 | 12.5 | 0.09787915 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.427 | 1 | 1.5168 / 64.1 | element 1 |
| 2 | 11.748 | 1.7 | 1.80518 / 25.4 | element 2 |
| 3 | 14.625 | d3 | air |  |
| 4 | -101.659 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 42.927 | 3 | 1.5168 / 64.1 | element 4 |
| 6 | -19.991 | 0.1 | air |  |
| 7 | 15.56 | 3.2 | 1.5168 / 64.1 | element 5 |
| 8 | -103.409 | d8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 7.424 | 2.1 | 1.717 / 47.9 | element 6 |
| 11 | 13.882 | 1 | air |  |
| 12 | 1700.275 | 1.8 | 1.7552 / 27.5 | element 7 |
| 13 | 6.579 | 2.1 | air |  |
| 14 | -111.629 | 2.1 | 1.67 / 57.1 | element 8 |
| 15 | -12.356 | 0.1 | air |  |
| 16 | 10.914 | 1.9 | 1.67 / 57.1 | element 9 |
| 17 | 45.488 | 1 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.0368 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 17.8 | mm | 0.0712 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r_6 = -9.991. It is -19.991: then the printed focal lengths of the parts (f_4-6 =
  83.009, second group 1/0.051) and of the whole lens follow and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
