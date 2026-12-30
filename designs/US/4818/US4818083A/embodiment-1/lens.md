# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7

- lens: US4818083A/embodiment-1
- source: US4818083A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 30.658 | 14.494 | 3 | 0.8207316 |
| 2 | 29 | not given | not given | 18.453 | 13.206 | 9.838 | 7.656 | 0.8205116 |
| 3 | 72 | 1.7 | not given | 30.158 | 1.5 | 12.332 | 5.162 | 0.821051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.1139 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 56.7068 | 0.6 | air |  |
| 3 | 63.5411 | 8.7 | 1.60311 / 60.7 | element 2 |
| 4 | -118.9448 | 0.15 | air |  |
| 5 | 34.664 | 5.9 | 1.60311 / 60.7 | element 3 |
| 6 | 96.5476 | d6 | air |  |
| 7 | 56.5891 | 1 | 1.834 / 37.16 | element 4 |
| 8 | 14.128 | 5.8 | air |  |
| 9 | -16.8744 | 1 | 1.697 / 48.51 | element 5 |
| 10 | 21.7195 | 3.8 | 1.84666 / 23.78 | element 6 |
| 11 | -80.2671 | d11 | air |  |
| 12 | 45.6568 | 4.9 | 1.7725 / 49.66 | element 7 |
| 13 | -60.9922 | 1 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 27.0781 | 3.6 | 1.6968 / 55.52 | element 8 |
| 16 | 158.3382 | 1.8 | air |  |
| 17 | -55.6584 | 1.1 | 1.84666 / 23.78 | element 9 |
| 18 | 67.479 | d18 | air |  |
| 19 | 441.5308 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | 29.7156 | 1 | air |  |
| 21 | 62.2357 | 3.8 | 1.6968 / 55.52 | element 11 |
| 22 | -31.9184 | 0.15 | air |  |
| 23 | 21.5326 | 3.3 | 1.6968 / 55.52 | element 12 |
| 24 | 118.4843 | d24 | air |  |
| 25 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
