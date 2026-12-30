# Zoom lens, 18 elements, 35.81 to 103.041 mm, f/3.5 to 4.2

- lens: US4498741A/embodiment-3
- source: US4498741A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.81 to 103.041
- f_number: 3.5 to 4.2
- half_field_deg: 32.167 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact, wide
magnification-variable zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 35.81 to 103.041 mm at f/3.5 to 4.2, with a half field of 32.167 to 11.3 degrees. The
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
| 1 | 35.81 | 3.5 | 32.167 | 2 | 26 | 3.248 | 6.882 | 54.913 |
| 2 | 61.321 | 3.8 | not given | 15 | 13 | 5.068 | 3.921 | 64.203 |
| 3 | 103.041 | 4.2 | 11.3 | 25 | 3 | 7.831 | 1 | 74.204 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.043 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 69.055 | 6.8 | 1.62299 / 58.2 | element 2 |
| 3 | -256.509 | 0.2 | air |  |
| 4 | 58.556 | 5.3 | 1.62299 / 58.2 | element 3 |
| 5 | 132.053 | d5 | air |  |
| 6 | -3676.132 | 1.2 | 1.713 / 53.8 | element 4 |
| 7 | 21.792 | 6.55 | air |  |
| 8 | -71.439 | 2.8 | 1.80518 / 25.4 | element 5 |
| 9 | -39.242 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 108.38 | 0.2 | air |  |
| 11 | 42.41 | 3 | 1.80518 / 25.4 | element 7 |
| 12 | 99.233 | d12 | air |  |
| 13 | 77.51 | 3.8 | 1.62299 / 58.2 | element 8 |
| 14 | -32.744 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -51.775 | 0.2 | air |  |
| 16 | 30.599 | 3.5 | 1.62299 / 58.2 | element 10 |
| 17 | 299.075 | d17 | air |  |
| 18 | 240.352 | 3 | 1.71736 / 29.5 | element 11 |
| 19 | -30.606 | 1.2 | 1.713 / 53.8 | element 12 |
| 20 | 66.053 | 1.8 | air |  |
| 21 | -33.222 | 1 | 1.713 / 53.8 | element 13 |
| 22 | 123.353 | d22 | air |  |
| 23 | -77.126 | 5.5 | 1.713 / 53.8 | element 14 |
| 24 | -16.55 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -27.355 | 0.2 | air |  |
| 26 | -225.578 | 1 | 1.8061 / 40.9 | element 16 |
| 27 | 23.987 | 7.5 | 1.62299 / 58.2 | element 17 |
| 28 | -54.984 | 0.2 | air |  |
| 29 | 51.229 | 5 | 1.62299 / 58.2 | element 18 |
| 30 | 130.32 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.81 | mm | 0.143 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 54.913 | mm | 0.21486 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 61.321 | mm | 0.245 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 64.203 | mm | 0.367926 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 103.041 | mm | 0.412 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.204 | mm | 0.618246 | printed | Embodiment 3 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 96.964 | mm | 0.02 | printed | Embodiment 3 in text.md |
| fg2 | focal length of group 2, surfaces 6 to 12 |  | -24.456 | mm | 0.02 | printed | Embodiment 3 in text.md |
| fg3 | focal length of group 3, surfaces 13 to 17 |  | 27.913 | mm | 0.02 | printed | Embodiment 3 in text.md |
| fg4 | focal length of group 4, surfaces 18 to 22 |  | -28.491 | mm | 0.02 | printed | Embodiment 3 in text.md |
| fg5 | focal length of group 5, surfaces 23 to 30 |  | 42.915 | mm | 0.02 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The five groups move separately in general.
- The table was read by an AI from the text of the patent and traced before it was taken.
