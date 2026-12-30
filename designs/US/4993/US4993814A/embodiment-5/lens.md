# Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.92

- lens: US4993814A/embodiment-5
- source: US4993814A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.3 to 25.5
- f_number: 2.86 to 3.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 13.3 to 25.5 mm at f/2.86 to 3.92. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 13.3 | 2.86 | 20.995 | 0.01 | 9.281846 |
| 2 | 17 | 3.18 | 12.627 | 2.628 | 9.281801 |
| 3 | 25.5 | 3.92 | 2.6 | 8.643 | 9.280942 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.752 | 1.6 | 1.713 / 53.93 | element 1 |
| 2 | 10.551 | 2.7 | air |  |
| 3 | 11.175 | 2.8 | 1.80518 / 25.43 | element 2 |
| 4 | 13.124 | d4 | air |  |
| 5 | 12.695 | 3 | 1.7725 / 49.77 | element 3 |
| 6 | -32.583 | 1.2 | air |  |
| 7 | infinity | 2.3 | air | stop |
| 8 | -9.351 | 3 | 1.74 / 28.26 | element 4 |
| 9 | 11.386 | 1.2 | air |  |
| 10 | 24.481 | 3.9 | 1.7725 / 49.77 | element 5 |
| 11 | -10.83 | d11 | air |  |
| 12 | infinity | 15.168 | 1.5168 / 64.12 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.3 | mm | 0.0532 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 25.5 | mm | 0.102 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
