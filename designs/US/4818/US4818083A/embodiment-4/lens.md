# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8

- lens: US4818083A/embodiment-4
- source: US4818083A
- example: Embodiment 4 in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 31.852 | 24.932 | 3 | 6.783475 |
| 2 | 29 | not given | not given | 19.076 | 13.776 | 21.747 | 6.185 | 6.783769 |
| 3 | 72 | 1.8 | not given | 31.852 | 1 | 25.234 | 2.698 | 6.783952 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.0963 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 55.0145 | 0.16 | air |  |
| 3 | 56.7336 | 7.2 | 1.60311 / 60.7 | element 2 |
| 4 | -163.8458 | 0.15 | air |  |
| 5 | 39.2075 | 5.1 | 1.60311 / 60.7 | element 3 |
| 6 | 130.5878 | d6 | air |  |
| 7 | 65.393 | 1 | 1.7725 / 49.66 | element 4 |
| 8 | 16.0137 | 6.5 | air |  |
| 9 | -20.56 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 24.3845 | 3.4 | 1.84666 / 23.78 | element 6 |
| 11 | -243.3111 | d11 | air |  |
| 12 | 239.6682 | 2.4 | 1.7725 / 49.66 | element 7 |
| 13 | -104.3267 | 1 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 98.7511 | 3.2 | 1.7725 / 49.66 | element 8 |
| 16 | -73.8104 | 1.3 | air |  |
| 17 | -34.9115 | 1.2 | 1.84666 / 23.78 | element 9 |
| 18 | -79.1788 | d18 | air |  |
| 19 | 236.7931 | 3.7 | 1.7725 / 49.66 | element 10 |
| 20 | -49.2961 | 0.15 | air |  |
| 21 | 36.8956 | 7.4 | 1.6968 / 55.52 | element 11 |
| 22 | -28.4243 | 1.2 | 1.84666 / 23.78 | element 12 |
| 23 | -740.9855 | d23 | air |  |
| 24 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- Radius 20 is missing in the table of the embodiment. The same table is printed again in the
  claims, with -49.2961; it gives the focal lengths of the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
