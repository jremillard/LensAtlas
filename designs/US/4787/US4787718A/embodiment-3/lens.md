# Zoom lens, 8 elements, 36 to 68 mm, f/2.88 to 5.26

- lens: US4787718A/embodiment-3
- source: US4787718A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 2.88 to 5.26
- half_field_deg: 30.99 to 17.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/2.88 to 5.26, with a half field of
30.99 to 17.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.88 | 30.99 | 6.02 | 1.3 | 11.62 | 8.13 |
| 2 | 50 | not given | not given | 4.96 | 2.35 | 5.27 | 21.99 |
| 3 | 68 | 5.26 | 17.64 | 3.9 | 3.42 | 1 | 39.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.81 | 3 | 1.62041 / 60.7 | element 1 |
| 2 | -2284.337 | 1.21 | air |  |
| 3 | -25.044 | 1.3 | 1.713 / 53.9 | element 2 |
| 4 | 30.246 | d4 | air |  |
| 5 | 51.089 | 3.03 | 1.71736 / 29.5 | element 3 |
| 6 | -23.059 | 0.1 | air |  |
| 7 | 42.663 | 3.39 | 1.5168 / 64.2 | element 4 |
| 8 | -16.47 | 1.3 | 1.80518 / 25.5 | element 5 |
| 9 | 28.516 | d9 | air |  |
| 10 | 32.458 | 3.32 | 1.66755 / 41.9 | element 6 |
| 11 | -32.107 | d11 | air |  |
| 12 | -32.53 | 2.69 | 1.80518 / 25.5 | element 7 |
| 13 | -21.887 | 6.45 | air |  |
| 14 | -16.417 | 1.5 | 1.7725 / 49.6 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.13 | mm | 0.216 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.99 | mm | 0.3 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.24 | mm | 0.408 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the space d11 at position 1 is 11.62, the
  patent text has 11.12. With this number the printed focal length and back focus follow at position
  1. The other positions are right as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
