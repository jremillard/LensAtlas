# Macro lens, 9 elements, 100 mm, f/2.8

- lens: US4653876A/example-2
- source: US4653876A
- example: Example 2, in text.md
- type: macro lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Close-up lens system". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
12.2 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 12.2 | infinity | 2.03 | 37.544892 |
| 2 | not given | not given | not given | 147.520627 | 66.12 | 37.527746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.526 | 4.07 | 1.7859 / 44.2 | element 1 |
| 2 | -4267.522 | 0.1 | air |  |
| 3 | 36.83 | 7.65 | 1.788 / 47.4 | element 2 |
| 4 | 66.795 | 2.33 | air |  |
| 5 | 141.154 | 4.06 | 1.76182 / 26.6 | element 3 |
| 6 | 30.113 | 16.01 | air |  |
| 7 | -30.32 | 2.24 | 1.7618 / 27.1 | element 4 |
| 8 | -70.372 | 8.64 | 1.81554 / 44.4 | element 5 |
| 9 | -40.206 | 0.1 | air |  |
| 10 | 171.267 | 5.09 | 1.7725 / 49.7 | element 6 |
| 11 | -92.122 | d11 | air |  |
| 12 | -115.406 | 6.13 | 1.80518 / 25.4 | element 7 |
| 13 | -64.414 | 14.08 | air |  |
| 14 | -43.997 | 2.45 | 1.85026 / 32.3 | element 8 |
| 15 | 114.325 | 1.55 | air |  |
| 16 | 85.374 | 7.63 | 1.64769 / 33.8 | element 9 |
| 17 | -103.353 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting, with an image as large as the object. The object distance is
  calculated from that.
