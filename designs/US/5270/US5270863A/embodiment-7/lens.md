# Zoom lens, 7 elements, 10 to 20 mm, f/3.9 to 5.7

- lens: US5270863A/embodiment-7
- source: US5270863A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 3.9 to 5.7
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/3.9 to 5.7, with a half field of 23 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 3.9 | 23 | 9.287 | 4.862 | 5.231 | 1.160996 |
| 2 | 14 | not given | not given | 4.96 | 6.288 | 8.133 | 1.160451 |
| 3 | 20 | 5.7 | 12 | 1 | 4.096 | 14.315 | 1.160746 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.2254 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 7.0727 | 3.134 | air |  |
| 3 | 9.3715 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 12.8371 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 18.8495 | 2.2 | 1.788 / 47.38 | element 3 |
| 7 | -16.8628 | 0.2 | air |  |
| 8 | 7.4023 | 2.9961 | 1.57309 / 42.57 | element 4 |
| 9 | -9.8516 | 2.9657 | 1.80518 / 25.43 | element 5 |
| 10 | 5.5407 | d10 | air |  |
| 11 | 19.6049 | 2.2 | 1.56732 / 42.83 | element 6 |
| 12 | -26.3728 | d12 | air |  |
| 13 | 69.5106 | 1.2 | 1.51633 / 64.15 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this surface as the pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.
