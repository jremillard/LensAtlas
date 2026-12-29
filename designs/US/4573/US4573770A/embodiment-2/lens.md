# Telephoto lens, 7 elements, 100 mm, f/4

- lens: US4573770A/embodiment-2
- source: US4573770A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 2.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 2.55
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 2.55 | infinity | 26.7082 | 11.0252 | 42.427579 |
| 2 | not given | not given | not given | 1122.5747 | 29.169 | 5.136 | 45.857518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.5419 | 2.912 | 1.456 / 90.31 | element 1 |
| 2 | -73.1087 | 0.3112 | air |  |
| 3 | 29.9494 | 3.9034 | 1.43389 / 95.15 | element 2 |
| 4 | -111.3338 | 1.1629 | air |  |
| 5 | -100.3938 | 1.6917 | 1.79952 / 42.24 | element 3 |
| 6 | 148.9689 | d6 | air |  |
| 7 | -54.0767 | 1.471 | 1.80518 / 25.43 | element 4 |
| 8 | -18.9307 | 0.8277 | 1.6134 / 43.84 | element 5 |
| 9 | 21.4914 | d9 | air |  |
| 10 | 100.5557 | 0.8159 | 1.70154 / 41.21 | element 6 |
| 11 | 15.124 | 2.1685 | 1.726 / 53.56 | element 7 |
| 12 | -56.5946 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints 1218 for the near object. With the image plane at rest this is the distance from
  the object to the image, not to surface 1; the object distance is calculated from it.
