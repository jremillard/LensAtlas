# Telephoto lens, 8 elements, 100 mm, f/4

- lens: US4573770A/embodiment-1
- source: US4573770A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 8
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

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 8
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

| position | focal length | F-number | half field (deg) | object distance | d6 | d11 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 2.55 | infinity | 19.6181 | 7.2647 | 47.485688 |
| 2 | not given | not given | not given | 1123.63 | 21.6039 | 2.1367 | 50.628943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.4586 | 2.9054 | 1.497 / 81.61 | element 1 |
| 2 | -81.4129 | 0.3106 | air |  |
| 3 | 26.7945 | 4.3918 | 1.43389 / 95.15 | element 2 |
| 4 | -87.9322 | 1.161 | air |  |
| 5 | -83.218 | 1.6889 | 1.8044 / 39.58 | element 3 |
| 6 | 184.2057 | d6 | air |  |
| 7 | -85.1515 | 1.4686 | 1.80518 / 25.43 | element 4 |
| 8 | -22.7746 | 0.8263 | 1.6134 / 43.84 | element 5 |
| 9 | 20.4856 | 1.4433 | air |  |
| 10 | -239.0739 | 0.8262 | 1.57309 / 42.57 | element 6 |
| 11 | 183.2627 | d11 | air |  |
| 12 | 58.0617 | 0.8145 | 1.62004 / 36.25 | element 7 |
| 13 | 34.5908 | 2.1649 | 1.618 / 63.38 | element 8 |
| 14 | -59.4044 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints 1216 for the near object. With the image plane at rest this is the distance from
  the object to the image, not to surface 1; the object distance is calculated from it.
