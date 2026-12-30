# Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.78

- lens: US4993814A/embodiment-2
- source: US4993814A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.3 to 25.5
- f_number: 2.86 to 3.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 13.3 to 25.5 mm at f/2.86 to 3.78. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 13.3 | 2.86 | 21.246 | 0.01 | 9.919685 |
| 2 | 17 | 3.13 | 12.855 | 2.607 | 9.920151 |
| 3 | 25.5 | 3.78 | 2.8 | 8.575 | 9.919839 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.293 | 1.6 | 1.713 / 53.95 | element 1 |
| 2 | 10.94 | 4 | air |  |
| 3 | 11.659 | 2.6 | 1.80518 / 25.43 | element 2 |
| 4 | 13.404 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 12.289 | 3.2 | 1.781 / 44.55 | element 3 |
| 7 | -27.792 | 2 | air |  |
| 8 | -12.228 | 3.7 | 1.7552 / 27.51 | element 4 |
| 9 | 11.756 | 1.2 | air |  |
| 10 | 24.831 | 3.7 | 1.7725 / 49.77 | element 5 |
| 11 | -15.078 | d11 | air |  |
| 12 | infinity | 15.168 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.3 | mm | 0.0532 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 25.5 | mm | 0.102 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
