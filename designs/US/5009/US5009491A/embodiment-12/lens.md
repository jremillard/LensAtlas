# Zoom lens, 10 elements, 9.75 to 28 mm, f/1.2 to 1.94

- lens: US5009491A/embodiment-12
- source: US5009491A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.75 to 28
- f_number: 1.2 to 1.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 9.75 to 28 mm at f/1.2 to 1.94. The table
gives 3 positions.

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
| 1 | 9.75 | 1.2 | 34.217 | 1.5 | 0.1209128 |
| 2 | 15.001 | 1.42 | 16.917 | 7.795 | 0.120279 |
| 3 | 28 | 1.94 | 2 | 23.382 | 0.118526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.918 | 1.3 | 1.72 / 50.3 | element 1 |
| 2 | 15.305 | 3.1 | 1.80518 / 25.4 | element 2 |
| 3 | 31.294 | d3 | air |  |
| 4 | -145.653 | 1 | 1.8051 / 25.4 | element 3 |
| 5 | 25.525 | 3.9 | 1.713 / 53.9 | element 4 |
| 6 | -38.862 | 0.1 | air |  |
| 7 | 28.611 | 3 | 1.713 / 53.9 | element 5 |
| 8 | -105.893 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 11.37 | 4 | 1.805 / 41 | element 6 |
| 11 | 15.111 | 3 | air |  |
| 12 | -65.853 | 1.7 | 1.7569 / 29.7 | element 7 |
| 13 | 9.269 | 2.6 | air |  |
| 14 | -84.682 | 1.9 | 1.713 / 53.9 | element 8 |
| 15 | -16.704 | 0.1 | air |  |
| 16 | 21.092 | 2.4 | 1.713 / 53.9 | element 9 |
| 17 | -29.224 | 2 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.75 | mm | 0.039 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
