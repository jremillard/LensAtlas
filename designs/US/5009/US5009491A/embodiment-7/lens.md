# Zoom lens, 11 elements, 9.75 to 28 mm, f/1.54 to 2.22

- lens: US5009491A/embodiment-7
- source: US5009491A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.75 to 28
- f_number: 1.54 to 2.22
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 9.75 to 28 mm at f/1.54 to 2.22. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d8 | d21 |
|---|---|---|---|---|---|
| 1 | 9.75 | 1.54 | 36.387 | 0.833 | 0.1568431 |
| 2 | 15 | 1.67 | 17.922 | 5.657 | 0.156456 |
| 3 | 28 | 2.22 | 2 | 17.6 | 0.1566773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.803 | 1.3 | 1.6935 / 50.3 | element 1 |
| 2 | 16.497 | 2.8 | 1.80518 / 25.4 | element 2 |
| 3 | 30.436 | d3 | air |  |
| 4 | 833.576 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 23.464 | 3.3 | 1.6935 / 53.4 | element 4 |
| 6 | -42.003 | 0.1 | air |  |
| 7 | 25.772 | 2.6 | 1.6935 / 53.4 | element 5 |
| 8 | -107.21 | d8 | air |  |
| 9 | infinity | 5 | 1.5168 / 64.1 | element 6 |
| 10 | infinity | 1.2 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | 7.395 | 2.1 | 1.805 / 41 | element 7 |
| 13 | 9.984 | 1.05 | air |  |
| 14 | 97.691 | 1.8 | 1.7569 / 29.7 | element 8 |
| 15 | 6.697 | 2.2 | air |  |
| 16 | -27.325 | 1.5 | 1.6935 / 53.4 | element 9 |
| 17 | -14.405 | 0.1 | air |  |
| 18 | 20.645 | 2.3 | 1.6935 / 53.4 | element 10 |
| 19 | -30.974 | 2 | air |  |
| 20 | infinity | 8.5 | 1.45851 / 67.9 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.75 | mm | 0.039 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints f = 9.75 to 26.5. The last number is 28.0: the spaces for the telephoto end
  give 28.001 mm, as in the sister embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
