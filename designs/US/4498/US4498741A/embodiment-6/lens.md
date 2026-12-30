# Zoom lens, 18 elements, 36.104 to 102.939 mm, f/3.5 to 4

- lens: US4498741A/embodiment-6
- source: US4498741A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.104 to 102.939
- f_number: 3.5 to 4
- half_field_deg: 32.05 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact, wide
magnification-variable zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 36.104 to 102.939 mm at f/3.5 to 4, with a half field of 32.05 to 11.3 degrees. The table
gives 3 positions.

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
| 1 | 36.104 | 3.5 | 32.05 | 2 | 21.942 | 2 | 7.7 | 59.06 |
| 2 | 59.515 | 3.8 | not given | 20.739 | 13.479 | 4.2 | 5.5 | 62.344 |
| 3 | 102.939 | 4 | 11.3 | 35.943 | 4.5 | 7 | 2.7 | 65.703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.98 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 78.165 | 7 | 1.62299 / 58.2 | element 2 |
| 3 | -298.992 | 0.2 | air |  |
| 4 | 50.294 | 5 | 1.62299 / 58.2 | element 3 |
| 5 | 84.902 | d5 | air |  |
| 6 | 259.037 | 1.2 | 1.713 / 53.8 | element 4 |
| 7 | 18.729 | 6.3 | air |  |
| 8 | -107.291 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -41.214 | 1 | 1.7725 / 49.6 | element 6 |
| 10 | 93.742 | 0.2 | air |  |
| 11 | 30.285 | 3 | 1.80518 / 25.4 | element 7 |
| 12 | 48.098 | d12 | air |  |
| 13 | 68.554 | 4.75 | 1.58913 / 61 | element 8 |
| 14 | -19.405 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -31.374 | 0.2 | air |  |
| 16 | 25.09 | 3.4 | 1.58913 / 61 | element 10 |
| 17 | 59.894 | d17 | air |  |
| 18 | 141.604 | 4 | 1.71736 / 29.5 | element 11 |
| 19 | -17.954 | 1 | 1.7725 / 49.6 | element 12 |
| 20 | 45.679 | 2 | air |  |
| 21 | -33.608 | 1 | 1.713 / 53.8 | element 13 |
| 22 | 205.992 | d22 | air |  |
| 23 | -121.883 | 5 | 1.713 / 53.8 | element 14 |
| 24 | -16.36 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -26.104 | 0.2 | air |  |
| 26 | -95.437 | 1 | 1.8061 / 40.9 | element 16 |
| 27 | 27.014 | 7.5 | 1.59183 / 61 | element 17 |
| 28 | -49.27 | 0.2 | air |  |
| 29 | 45.071 | 4.3 | 1.58913 / 61 | element 18 |
| 30 | 258.896 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.104 | mm | 0.144 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 59.06 | mm | 0.216624 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 59.515 | mm | 0.238 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 62.344 | mm | 0.35709 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102.939 | mm | 0.412 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.703 | mm | 0.617634 | printed | Embodiment 6 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 105.484 | mm | 0.02 | printed | Embodiment 6 in text.md |
| fg2 | focal length of group 2, surfaces 6 to 12 |  | -23.974 | mm | 0.02 | printed | Embodiment 6 in text.md |
| fg3 | focal length of group 3, surfaces 13 to 17 |  | 27.034 | mm | 0.02 | printed | Embodiment 6 in text.md |
| fg5 | focal length of group 5, surfaces 23 to 30 |  | 38.12 | mm | 0.02 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Claim 16 prints the radius of surface 24 as -16.860. With it the focal lengths are 35.79, 58.97
  and 101.96; the -16.360 of the description gives the printed ones.
- The five groups move separately in general. The third and the fifth group move together.
- The index of the glass behind surface 27 is printed as 1.59813. Used here: 1.59183, two digits
  changed round. With it the focal length of the last group is 38.121 (printed 38.120), and the
  focal lengths and image distances fit within 0.02 %. With the printed number they are 2 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
