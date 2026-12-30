# Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.7

- lens: US4818083A/embodiment-11
- source: US4818083A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 34.647 | 25.673 | 3.797 | 6.741896 |
| 2 | 29 | not given | not given | 20.518 | 15.129 | 22.821 | 6.65 | 6.74143 |
| 3 | 72 | 1.7 | not given | 34.647 | 1 | 26.471 | 3 | 6.742 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.2138 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 59.5678 | 0.1 | air |  |
| 3 | 61.2093 | 7.3 | 1.60311 / 60.7 | element 2 |
| 4 | -184.1545 | 0.15 | air |  |
| 5 | 44.0378 | 5.1 | 1.6968 / 55.52 | element 3 |
| 6 | 151.5499 | d6 | air |  |
| 7 | 74.2547 | 1 | 1.7725 / 49.66 | element 4 |
| 8 | 17.1596 | 6.9 | air |  |
| 9 | -22.7122 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 26.8421 | 3.9 | 1.84666 / 23.78 | element 6 |
| 11 | -196.2969 | d11 | air |  |
| 12 | 88.2234 | 3.8 | 1.7725 / 49.66 | element 7 |
| 13 | -48.8973 | 1.3 | air |  |
| 14 | -27.5304 | 1.2 | 1.84666 / 23.78 | element 8 |
| 15 | -42.9386 | 1.5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 454.7542 | 3.7 | 1.6968 / 55.52 | element 9 |
| 18 | -42.3595 | 0.15 | air |  |
| 19 | 31.6599 | 6.6 | 1.6968 / 55.52 | element 10 |
| 20 | -31.5807 | 1.2 | 1.84666 / 23.78 | element 11 |
| 21 | 401.9241 | d21 | air |  |
| 22 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- Thickness 5 is 5.1000 here and 5.0000 in the claim that repeats this table. With 5.1000 the focal
  lengths and the image distance follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
