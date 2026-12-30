# Zoom lens, 5 elements, 14.2 to 23.4 mm, f/3.5 to 4.4

- lens: US4993814A/embodiment-20
- source: US4993814A
- example: Embodiment 20 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.2 to 23.4
- f_number: 3.5 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 5 elements
with spherical surfaces only. The focal length is 14.2 to 23.4 mm at f/3.5 to 4.4. The table gives 3
positions.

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

| position | focal length | F-number | d2 | d8 | d11 |
|---|---|---|---|---|---|
| 1 | 14.2 | 3.5 | 13.87 | 1 | 10.05196 |
| 2 | 17 | 3.8 | 8.646 | 2.545 | 10.05192 |
| 3 | 23.4 | 4.4 | 1.4 | 6.076 | 10.05232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.58913 / 61.11 | element 1 |
| 2 | 16.832 | d2 | air |  |
| 3 | 10.265 | 2.7 | 1.8075 / 35.43 | element 2 |
| 4 | -35.205 | 2 | air |  |
| 5 | -8.666 | 1.7 | 1.80518 / 25.43 | element 3 |
| 6 | 10.138 | 1.1 | air |  |
| 7 | 26.379 | 2.6 | 1.7545 / 51.57 | element 4 |
| 8 | -8.268 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | infinity | 8 | 1.5168 / 64.12 | element 5 |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.0568 | printed | Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
