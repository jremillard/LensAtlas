# Zoom lens, 13 elements, 29.08 to 101.33 mm, f/4.1 to 5.8

- lens: US6353505B1/embodiment-2
- source: US6353505B1
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.08 to 101.33
- f_number: 4.1 to 5.8
- half_field_deg: 37.7 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 29.08 to 101.33 mm at f/4.1 to 5.8, with
a half field of 37.7 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 29.08 | 4.1 | 37.7 | 1.79 | 9.17 | 4.63 | 38 |
| 2 | 49.98 | 4.6 | 22.8 | 15.21 | 5.37 | 3.61 | 47.66 |
| 3 | 101.33 | 5.8 | 11.8 | 29.04 | 1.01 | 2.81 | 62.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.79 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 60.067 | 7.4 | 1.60311 / 60.7 | element 2 |
| 3 | -773.915 | 0.1 | air |  |
| 4 | 43.203 | 5.3 | 1.6968 / 55.5 | element 3 |
| 5 | 113.073 | d5 | air |  |
| 6 | 52.375 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 11.265 | 4.31 | air |  |
| 8 | -46.907 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 29.56 | 0.1 | air |  |
| 10 | 19.709 | 3.05 | 1.84666 / 23.8 | element 6 |
| 11 | -74.14 | 0.8 | air |  |
| 12 | -24.654 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -198.674 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 17.579 | 3.6 | 1.6968 / 55.5 | element 8 |
| 16 | -87.318 | 0.1 | air |  |
| 17 | 30.862 | 2.6 | 1.54814 / 45.8 | element 9 |
| 18 | -67.45 | 1.45 | air |  |
| 19 | -16.506 | 1.5 | 1.84666 / 23.8 | element 10 |
| 20 | 409.28 | d20 | air |  |
| 21 | -89.472 | 3.03 | 1.58144 / 40.7 | element 11 |
| 22 | -13.59 | 0.1 | air |  |
| 23 | 50.451 | 3 | 1.48749 / 70.2 | element 12 |
| 24 | -26.456 | 1.81 | air |  |
| 25 | -11.902 | 1.6 | 1.83481 / 42.7 | element 13 |
| 26 | -32.6 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.08 | mm | 0.116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38 | mm | 0.17448 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.98 | mm | 0.2 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.66 | mm | 0.29988 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.17 | mm | 0.60798 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
