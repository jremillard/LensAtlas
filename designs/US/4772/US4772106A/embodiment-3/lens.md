# Zoom lens, 5 elements, 41.2 to 58.2 mm, f/4.6 to 6.6

- lens: US4772106A/embodiment-3
- source: US4772106A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41.2 to 58.2
- f_number: 4.6 to 6.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 5
elements with spherical surfaces only. The focal length is 41.2 to 58.2 mm at f/4.6 to 6.6. The
table gives 2 positions.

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

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 41.2 | 4.6 | 11.762 | 13.00142 |
| 2 | 58.2 | 6.6 | 3.263 | 33.50241 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.269 | 4.5 | 1.72825 / 28.46 | element 1 |
| 2 | 46.496 | 1.34 | air |  |
| 3 | -116.6 | 1 | 1.80518 / 25.43 | element 2 |
| 4 | 8.804 | 3.15 | air |  |
| 5 | 16.153 | 10.39 | 1.54739 / 53.55 | element 3 |
| 6 | -13.748 | 1.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -89.808 | 3 | 1.6398 / 34.48 | element 4 |
| 9 | -23.296 | 3.13 | air |  |
| 10 | -16.391 | 1.1 | 1.834 / 37.16 | element 5 |
| 11 | -644.321 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 58.2 | mm | 0.233 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 3 is -116.6, the patent
  text has -111.600. With this number both printed focal lengths follow within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
