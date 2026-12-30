# Zoom lens, 5 elements, 13.6 to 22.8 mm, f/3.5 to 4.5

- lens: US4993814A/embodiment-15
- source: US4993814A
- example: Embodiment 15 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.6 to 22.8
- f_number: 3.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 5 elements
with spherical surfaces only. The focal length is 13.6 to 22.8 mm at f/3.5 to 4.5. The table gives 3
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

| position | focal length | F-number | d2 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 13.6 | 3.5 | 13.716 | 2 | 8.641678 |
| 2 | 16.4 | 3.8 | 8.421 | 3.531 | 8.64169 |
| 3 | 22.8 | 4.5 | 1.2 | 7.03 | 8.643073 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.67 / 57.07 | element 1 |
| 2 | 18.611 | d2 | air |  |
| 3 | 8.291 | 2.8 | 1.7495 / 35.17 | element 2 |
| 4 | -56.714 | 2 | air |  |
| 5 | -8.94 | 1.5 | 1.80518 / 25.43 | element 3 |
| 6 | 7.768 | 1.1 | air |  |
| 7 | 15.592 | 2.5 | 1.77 / 48.92 | element 4 |
| 8 | -8.712 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | infinity | 8 | 1.5168 / 64.12 | element 5 |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.6 | mm | 0.0544 | printed | Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 16.4 | mm | 0.0656 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 22.8 | mm | 0.0912 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
