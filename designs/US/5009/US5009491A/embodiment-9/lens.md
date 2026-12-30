# Zoom lens, 10 elements, 9.75 to 28 mm, f/1.43 to 2.19

- lens: US5009491A/embodiment-9
- source: US5009491A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.75 to 28
- f_number: 1.43 to 2.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 9.75 to 28 mm at f/1.43 to 2.19. The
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

| position | focal length | F-number | d3 | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 9.75 | 1.43 | 40.195 | 0.837 | 0.2813989 |
| 2 | 15.001 | 1.62 | 19.792 | 7.069 | 0.2813118 |
| 3 | 28 | 2.19 | 2.2 | 22.5 | 0.2810773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -192.77 | 1.3 | 1.6935 / 50.3 | element 1 |
| 2 | 16.973 | 3.2 | 1.80518 / 25.4 | element 2 |
| 3 | 29.745 | d3 | air |  |
| 4 | 108.645 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 20.936 | 2.9 | 1.6935 / 53.4 | element 4 |
| 6 | -127.41 | 0.1 | air |  |
| 7 | 30.443 | 2.5 | 1.6935 / 53.4 | element 5 |
| 8 | -78.08 | d8 | air |  |
| 9 | infinity | 5 | 1.5168 / 64.1 | element 6 |
| 10 | infinity | 1.2 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 7.367 | 2.5 | 1.805 / 41 | element 7 |
| 13 | 11.37 | 1 | air |  |
| 14 | 73.341 | 1.8 | 1.7569 / 29.7 | element 8 |
| 15 | 5.816 | 2.2 | air |  |
| 16 | 14.02 | 2.6 | 1.6935 / 53.4 | element 9 |
| 17 | -16.388 | 2 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.75 | mm | 0.039 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
