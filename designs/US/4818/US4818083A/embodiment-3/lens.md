# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8

- lens: US4818083A/embodiment-3
- source: US4818083A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.8. The table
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
| 1 | 12 | 1.2 | not given | 1 | 31.38 | 21.754 | 3 | 6.733341 |
| 2 | 29 | not given | not given | 17.251 | 15.129 | 16.513 | 8.241 | 6.733062 |
| 3 | 72 | 1.8 | not given | 27.885 | 4.495 | 18.24 | 6.513 | 6.733507 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.7332 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 52.2449 | 0.3 | air |  |
| 3 | 56.2238 | 7.2 | 1.60311 / 60.7 | element 2 |
| 4 | -161.1663 | 0.15 | air |  |
| 5 | 34.5295 | 5.7 | 1.60311 / 60.7 | element 3 |
| 6 | 114.2507 | d6 | air |  |
| 7 | 50.8351 | 1 | 1.834 / 37.16 | element 4 |
| 8 | 13.7931 | 6.8 | air |  |
| 9 | -16.1577 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 22.2461 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -161.9847 | d11 | air |  |
| 12 | -1356.9084 | 3.7 | 1.834 / 37.16 | element 7 |
| 13 | -44.0824 | 1 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 41.3545 | 4.5 | 1.6968 / 55.52 | element 8 |
| 16 | -136.6095 | 1.3 | air |  |
| 17 | -51.0155 | 1.1 | 1.84666 / 23.78 | element 9 |
| 18 | 351.8015 | d18 | air |  |
| 19 | 71.3423 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | 32.6618 | 1.1 | air |  |
| 21 | 51.4512 | 5.9 | 1.48749 / 70.2 | element 11 |
| 22 | -33.916 | 0.15 | air |  |
| 23 | 25.4014 | 5.1 | 1.48749 / 70.2 | element 12 |
| 24 | -375.764 | d24 | air |  |
| 25 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- Misprint: the table prints +51.0155 for radius 17. With the minus sign the focal lengths are those
  of all other embodiments (12.36, 29.40, 69.80) and the image stays in one place (within 0.001 mm);
  as printed it moves by 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
