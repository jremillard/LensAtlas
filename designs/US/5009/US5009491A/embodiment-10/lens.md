# Zoom lens, 10 elements, 10.2 to 29.4 mm, f/1.43 to 2.3

- lens: US5009491A/embodiment-10
- source: US5009491A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.2 to 29.4
- f_number: 1.43 to 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 10.2 to 29.4 mm at f/1.43 to 2.3. The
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
| 1 | 10.2 | 1.43 | 37.826 | 1 | 0.3070624 |
| 2 | 15.002 | 1.65 | 20.37 | 6.671 | 0.3069983 |
| 3 | 29.4 | 2.3 | 2.2 | 23.686 | 0.3064577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.342 | 1.3 | 1.6935 / 53.4 | element 1 |
| 2 | 19.137 | 2.9 | 1.80518 / 25.4 | element 2 |
| 3 | 35.913 | d3 | air |  |
| 4 | -82.466 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 36.972 | 3.1 | 1.691 / 54.8 | element 4 |
| 6 | -31.7 | 0.1 | air |  |
| 7 | 28.563 | 2.5 | 1.691 / 54.8 | element 5 |
| 8 | -147.799 | d8 | air |  |
| 9 | infinity | 5 | 1.5168 / 64.1 | element 6 |
| 10 | infinity | 1.2 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 7.573 | 3 | 1.805 / 41 | element 7 |
| 13 | 12.151 | 0.9 | air |  |
| 14 | 48.218 | 1.8 | 1.7569 / 29.7 | element 8 |
| 15 | 5.659 | 2.2 | air |  |
| 16 | 19.107 | 2.6 | 1.6935 / 53.4 | element 9 |
| 17 | -18.0212 | 2 | air |  |
| 18 | infinity | 8.5 | 1.45851 / 67.9 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.0408 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
