# Zoom lens, 10 elements, 10.3 to 29.4 mm, f/1.23 to 2.05

- lens: US5009491A/embodiment-13
- source: US5009491A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.4
- f_number: 1.23 to 2.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 10.3 to 29.4 mm at f/1.23 to 2.05. The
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
| 1 | 10.3 | 1.23 | 32.398 | 1.5 | 0.08280895 |
| 2 | 16.001 | 1.48 | 16.003 | 9.246 | 0.08285968 |
| 3 | 29.4 | 2.05 | 2.5 | 27.457 | 0.0826245 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.668 | 1.3 | 1.713 / 53.9 | element 1 |
| 2 | 16.478 | 3 | 1.80518 / 25.4 | element 2 |
| 3 | 32.653 | d3 | air |  |
| 4 | 244.395 | 1.1 | 1.80518 / 25.4 | element 3 |
| 5 | 21.277 | 3.8 | 1.713 / 53.9 | element 4 |
| 6 | -71.815 | 0.1 | air |  |
| 7 | 33.45 | 3 | 1.713 / 53.9 | element 5 |
| 8 | -73.387 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 11.799 | 4 | 1.805 / 41 | element 6 |
| 11 | 18.578 | 3 | air |  |
| 12 | -115.597 | 1.7 | 1.7569 / 29.7 | element 7 |
| 13 | 9.136 | 2.6 | air |  |
| 14 | -81.329 | 1.9 | 1.713 / 53.9 | element 8 |
| 15 | -17.643 | 0.1 | air |  |
| 16 | 21.429 | 2.4 | 1.713 / 53.9 | element 9 |
| 17 | -38.193 | 2 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
