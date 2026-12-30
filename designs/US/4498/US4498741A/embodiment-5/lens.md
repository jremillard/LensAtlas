# Zoom lens, 18 elements, 35.883 to 132.932 mm, f/4 to 4.5

- lens: US4498741A/embodiment-5
- source: US4498741A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.883 to 132.932
- f_number: 4 to 4.5
- half_field_deg: 32.267 to 8.567
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact, wide
magnification-variable zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 35.883 to 132.932 mm at f/4 to 4.5, with a half field of 32.267 to 8.567 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.883 | 4 | 32.267 | 2 | 33.149 | 2 | 9 | 59.917 |
| 2 | 72.585 | 4.2 | not given | 21.875 | 15.509 | 5.5 | 5.5 | 67.297 |
| 3 | 132.932 | 4.5 | 8.567 | 36.693 | 3 | 9 | 2 | 70.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.807 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 49.15 | 10 | 1.62299 / 58.2 | element 2 |
| 3 | 2402.421 | 0.2 | air |  |
| 4 | 84.472 | 5 | 1.62299 / 58.2 | element 3 |
| 5 | 149.339 | d5 | air |  |
| 6 | 515.057 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 23.383 | 6.55 | air |  |
| 8 | -97.957 | 2.8 | 1.80518 / 25.4 | element 5 |
| 9 | -48.976 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 111.808 | 0.2 | air |  |
| 11 | 40.421 | 3 | 1.80518 / 25.4 | element 7 |
| 12 | 81.902 | d12 | air |  |
| 13 | 77.746 | 3.8 | 1.62299 / 58.2 | element 8 |
| 14 | -32.635 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -48.929 | 0.2 | air |  |
| 16 | 26.561 | 4 | 1.51633 / 64.1 | element 10 |
| 17 | 78.257 | d17 | air |  |
| 18 | 89.883 | 3 | 1.71736 / 29.5 | element 11 |
| 19 | -27.834 | 1.2 | 1.713 / 53.8 | element 12 |
| 20 | 53.655 | 1.5 | air |  |
| 21 | -32.823 | 1 | 1.7725 / 49.6 | element 13 |
| 22 | 82.977 | d22 | air |  |
| 23 | -113.128 | 5.5 | 1.713 / 53.8 | element 14 |
| 24 | -16.331 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -26.955 | 0.2 | air |  |
| 26 | -564.041 | 1 | 1.8061 / 40.9 | element 16 |
| 27 | 26.471 | 7.5 | 1.62299 / 58.2 | element 17 |
| 28 | -68.614 | 0.2 | air |  |
| 29 | 41.394 | 4 | 1.62299 / 58.2 | element 18 |
| 30 | 73.597 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.883 | mm | 0.144 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 59.917 | mm | 0.215298 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 72.585 | mm | 0.29 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 67.297 | mm | 0.43551 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 132.932 | mm | 0.532 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.48 | mm | 0.797592 | printed | Embodiment 5 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 106.569 | mm | 0.02 | printed | Embodiment 5 in text.md |
| fg2 | focal length of group 2, surfaces 6 to 12 |  | -27.231 | mm | 0.02 | printed | Embodiment 5 in text.md |
| fg4 | focal length of group 4, surfaces 18 to 22 |  | -26.68 | mm | 0.02 | printed | Embodiment 5 in text.md |
| fg5 | focal length of group 5, surfaces 23 to 30 |  | 38.525 | mm | 0.02 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The five groups move separately in general. The third and the fifth group move together.
- The table was read by an AI from the text of the patent and traced before it was taken.
