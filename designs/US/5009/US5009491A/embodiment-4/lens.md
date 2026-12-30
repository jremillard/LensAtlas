# Zoom lens, 10 elements, 9.2 to 26.5 mm, f/1.63 to 2.45

- lens: US5009491A/embodiment-4
- source: US5009491A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 26.5
- f_number: 1.63 to 2.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 9.2 to 26.5 mm at f/1.63 to 2.45. The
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
| 1 | 9.2 | 1.63 | 37.053 | 2.617 | 0.8940019 |
| 2 | 14.999 | 1.86 | 16.765 | 9.115 | 0.8942493 |
| 3 | 26.5 | 2.45 | 2.8 | 22 | 0.8943831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.846 | 1.3 | 1.6172 / 54 | element 1 |
| 2 | 13.652 | 3.1 | 1.80518 / 25.4 | element 2 |
| 3 | 21.561 | d3 | air |  |
| 4 | 5247.416 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 28.258 | 3.1 | 1.5168 / 64.1 | element 4 |
| 6 | -28.191 | 0.1 | air |  |
| 7 | 21.573 | 2.7 | 1.58913 / 61.1 | element 5 |
| 8 | -86.791 | d8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 6.994 | 2.3 | 1.744 / 44.9 | element 6 |
| 11 | 10.892 | 1 | air |  |
| 12 | 55.132 | 1.8 | 1.7569 / 29.7 | element 7 |
| 13 | 5.94 | 2.3 | air |  |
| 14 | -21.548 | 1.5 | 1.6935 / 53.4 | element 8 |
| 15 | -14.136 | 0.1 | air |  |
| 16 | 15.18 | 2.2 | 1.6935 / 53.4 | element 9 |
| 17 | -49.648 | 2 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.0368 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 26.5 | mm | 0.106 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
