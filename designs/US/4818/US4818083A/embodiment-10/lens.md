# Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4

- lens: US4818083A/embodiment-10
- source: US4818083A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 36.591 | 24.419 | 3.915 | 6.295594 |
| 2 | 29 | not given | not given | 21.561 | 16.03 | 21.834 | 6.499 | 6.295937 |
| 3 | 72 | 1.4 | not given | 36.591 | 1 | 25.333 | 3 | 6.295404 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.6769 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 59.8399 | 9.9 | 1.60311 / 60.7 | element 2 |
| 3 | -158.8523 | 0.15 | air |  |
| 4 | 44.0533 | 5.2 | 1.6968 / 55.52 | element 3 |
| 5 | 89.2553 | d5 | air |  |
| 6 | 74.93 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 18.2563 | 6.3 | air |  |
| 8 | -22.3794 | 1 | 1.6779 / 55.33 | element 5 |
| 9 | 28.214 | 4 | 1.84666 / 23.78 | element 6 |
| 10 | -121.1135 | d10 | air |  |
| 11 | 151.6487 | 4.2 | 1.834 / 37.16 | element 7 |
| 12 | -36.0357 | 1 | air |  |
| 13 | -25.4309 | 1.2 | 1.84666 / 23.78 | element 8 |
| 14 | -50.7361 | 1.6 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 265.2715 | 3.9 | 1.7725 / 49.66 | element 9 |
| 17 | -43.6405 | 0.15 | air |  |
| 18 | 37.655 | 7.2 | 1.6968 / 55.52 | element 10 |
| 19 | -29.0405 | 1.2 | 1.84666 / 23.78 | element 11 |
| 20 | -4474.8116 | d20 | air |  |
| 21 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
