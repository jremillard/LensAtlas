# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8

- lens: US4818083A/embodiment-5
- source: US4818083A
- example: Embodiment 5 in text.md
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
| 1 | 12 | 1.2 | not given | 1 | 35.159 | 22.509 | 3.578 | 6.784214 |
| 2 | 29 | not given | not given | 20.703 | 15.456 | 19.488 | 6.598 | 6.784359 |
| 3 | 72 | 1.8 | not given | 35.159 | 1 | 23.086 | 3 | 6.785436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.5683 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 59.6039 | 0.13 | air |  |
| 3 | 61.5281 | 7.1 | 1.60311 / 60.7 | element 2 |
| 4 | -150.6907 | 0.15 | air |  |
| 5 | 42.229 | 4.7 | 1.72 / 50.25 | element 3 |
| 6 | 119.9301 | d6 | air |  |
| 7 | 49.8486 | 1 | 1.834 / 37.16 | element 4 |
| 8 | 16.3739 | 6.9 | air |  |
| 9 | -21.0451 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 24.8249 | 3.9 | 1.84666 / 23.78 | element 6 |
| 11 | -148.0327 | d11 | air |  |
| 12 | 199.9856 | 2.4 | 1.80518 / 25.43 | element 7 |
| 13 | -84.5931 | 1 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 50.2773 | 3.7 | 1.7725 / 49.66 | element 8 |
| 16 | -107.1752 | 1.2 | air |  |
| 17 | -42.6456 | 1.2 | 1.84666 / 23.78 | element 9 |
| 18 | 129.7076 | d18 | air |  |
| 19 | 352.8759 | 4.2 | 1.7725 / 49.66 | element 10 |
| 20 | -41.6555 | 0.15 | air |  |
| 21 | 33.3832 | 7.8 | 1.6968 / 55.52 | element 11 |
| 22 | -29.801 | 1.2 | 1.84666 / 23.78 | element 12 |
| 23 | 540.8846 | d23 | air |  |
| 24 | infinity | 14 | 1.51633 / 64.15 | filter or cover plate |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the numbers give 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72 for
  all embodiments. The image stays in one place in all three positions with the numbers as printed,
  so the printed focal lengths are nominal values and not a sign of a misprint. The tolerance is
  wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
