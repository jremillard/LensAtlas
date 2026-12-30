# Camera lens, 11 elements, 1 mm, f/3.6

- lens: US4436382A/embodiment-1
- source: US4436382A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type super wide angle lens
system". It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/3.6, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0262 | 0.3833 | 1.48749 / 70.15 | element 1 |
| 2 | 4.9948 | 0.0048 | air |  |
| 3 | 1.0052 | 0.0605 | 1.788 / 47.43 | element 2 |
| 4 | 0.6688 | 0.3712 | air |  |
| 5 | 2.7154 | 0.0484 | 1.788 / 47.43 | element 3 |
| 6 | 0.7346 | 0.2421 | air |  |
| 7 | 36.3424 | 0.121 | 1.72916 / 54.68 | element 4 |
| 8 | -4.6046 | 0.0048 | air |  |
| 9 | 1.0454 | 0.0484 | 1.6425 / 58.37 | element 5 |
| 10 | 0.5394 | 0.2017 | air |  |
| 11 | infinity | 0.0484 | 1.51633 / 64.15 | plate |
| 12 | infinity | 0.0202 | air |  |
| 13 | 1.1554 | 0.0403 | 1.72 / 50.25 | element 6 |
| 14 | 0.5717 | 0.4236 | 1.64769 / 33.8 | element 7 |
| 15 | -1.0499 | 0.0807 | air |  |
| 16 | -2.2593 | 0.4236 | 1.72342 / 38.03 | element 8 |
| 17 | -0.5011 | 0.0484 | 1.80518 / 25.43 | element 9 |
| 18 | 2.4512 | 0.0403 | air |  |
| 19 | -3.2693 | 0.1412 | 1.56965 / 49.33 | element 10 |
| 20 | -0.7181 | 0.0048 | air |  |
| 21 | -9.516 | 0.1009 | 1.60311 / 60.7 | element 11 |
| 22 | -1.3603 | 1.952317 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
