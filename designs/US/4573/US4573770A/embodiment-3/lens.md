# Telephoto lens, 7 elements, 100 mm, f/4

- lens: US4573770A/embodiment-3
- source: US4573770A
- example: Embodiment 3, in text.md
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
| 1 | 100 | 4 | 2.55 | infinity | 20.5368 | 10.5959 | 47.168072 |
| 2 | not given | not given | not given | 1122.0387 | 22.545 | 3.925 | 51.851939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.8447 | 2.9072 | 1.497 / 81.61 | element 1 |
| 2 | -77.8818 | 0.3116 | air |  |
| 3 | 29.0626 | 4.3123 | 1.43389 / 95.15 | element 2 |
| 4 | -81.538 | 1.1616 | air |  |
| 5 | -76.2256 | 1.6898 | 1.8044 / 39.58 | element 3 |
| 6 | 212.5711 | d6 | air |  |
| 7 | -118.6128 | 1.4691 | 1.80518 / 25.43 | element 4 |
| 8 | -24.981 | 0.8274 | 1.6134 / 43.84 | element 5 |
| 9 | 23.6617 | d9 | air |  |
| 10 | 193.4989 | 0.815 | 1.68893 / 31.08 | element 6 |
| 11 | 19.8467 | 2.1665 | 1.70154 / 41.21 | element 7 |
| 12 | -70.201 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints 1216 for the near object. With the image plane at rest this is the distance from
  the object to the image, not to surface 1; the object distance is calculated from it.
