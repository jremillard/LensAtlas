# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7

- lens: US4818083A/embodiment-7
- source: US4818083A
- example: Embodiment 7 in text.md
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
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 29.856 | 20.227 | 3 | 6.800748 |
| 2 | 29 | not given | not given | 18.238 | 12.618 | 17.009 | 6.218 | 6.800331 |
| 3 | 72 | 1.7 | not given | 29.856 | 1 | 20.933 | 2.294 | 6.801034 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.9365 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 53.4205 | 0.3 | air |  |
| 3 | 57.0057 | 7.9 | 1.60311 / 60.7 | element 2 |
| 4 | -170.2011 | 0.15 | air |  |
| 5 | 39.4171 | 5.5 | 1.6968 / 55.52 | element 3 |
| 6 | 156.9904 | d6 | air |  |
| 7 | 46.4325 | 1 | 1.834 / 37.16 | element 4 |
| 8 | 13.9757 | 6 | air |  |
| 9 | -18.4154 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 21.9302 | 3.5 | 1.84666 / 23.78 | element 6 |
| 11 | -117.8717 | d11 | air |  |
| 12 | 296.3316 | 3.5 | 1.72 / 50.25 | element 7 |
| 13 | -46.7165 | 0.15 | air |  |
| 14 | 34.5044 | 2.8 | 1.72 / 50.25 | element 8 |
| 15 | 89.5454 | 2.9 | air |  |
| 16 | -41.4221 | 1.1 | 1.84666 / 23.78 | element 9 |
| 17 | -99.0301 | 1.5 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -184.2482 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | 33.338 | 0.35 | air |  |
| 21 | 39.5753 | 5.6 | 1.6968 / 55.52 | element 11 |
| 22 | -33.5001 | 0.15 | air |  |
| 23 | 26.6392 | 4 | 1.6968 / 55.52 | element 12 |
| 24 | 703.8247 | d24 | air |  |
| 25 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- Surface 18 is a flat surface without glass at the place where the other embodiments print the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
