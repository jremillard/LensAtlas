# Zoom lens, 10 elements, 11.2 to 32.3 mm, f/1.62 to 2.28

- lens: US5009491A/embodiment-2
- source: US5009491A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.2 to 32.3
- f_number: 1.62 to 2.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 11.2 to 32.3 mm at f/1.62 to 2.28. The
table gives 3 positions.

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
| 1 | 11.2 | 1.62 | 30.459 | 1 | 2.480702 |
| 2 | 15.499 | 1.62 | 18.713 | 6.931 | 2.480755 |
| 3 | 32.3 | 2.28 | 2.8 | 30.105 | 2.480618 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.337 | 1.3 | 1.691 / 54.8 | element 1 |
| 2 | 15.385 | 2.7 | 1.80518 / 25.4 | element 2 |
| 3 | 32.644 | d3 | air |  |
| 4 | -234.791 | 2.5 | 1.691 / 54.8 | element 3 |
| 5 | -26.387 | 0.1 | air |  |
| 6 | 20.859 | 4.1 | 1.691 / 54.8 | element 4 |
| 7 | -32.359 | 1.2 | 1.80518 / 25.4 | element 5 |
| 8 | 46.371 | d8 | air |  |
| 9 | infinity | 1.3 | air | stop |
| 10 | 8.315 | 2.5 | 1.805 / 41 | element 6 |
| 11 | 14.197 | 0.8 | air |  |
| 12 | 2907.23 | 2.1 | 1.7545 / 32.8 | element 7 |
| 13 | 7.559 | 2.1 | air |  |
| 14 | -25.475 | 1.8 | 1.6935 / 50.3 | element 8 |
| 15 | -12.031 | 0.1 | air |  |
| 16 | 21.195 | 2 | 1.6935 / 50.3 | element 9 |
| 17 | -86.5 | 2 | air |  |
| 18 | infinity | 8 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.2 | mm | 0.0448 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 32.3 | mm | 0.129 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
