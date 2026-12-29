# Macro lens, 7 elements, 100 mm, f/2.8

- lens: US4653876A/example-3
- source: US4653876A
- example: Example 3, in text.md
- type: macro lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Close-up lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
12.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 12.3 | infinity | 2.5 | 73.929295 |
| 2 | not given | not given | not given | 153.16608 | 70 | 73.928132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.196 | 6.91 | 1.8061 / 40.9 | element 1 |
| 2 | -444.535 | 7.32 | air |  |
| 3 | -47.433 | 1.6 | 1.6727 / 32.1 | element 2 |
| 4 | 89.032 | 6.92 | air |  |
| 5 | -46.583 | 2 | 1.72151 / 29.2 | element 3 |
| 6 | 332.205 | 7.52 | 1.7725 / 49.7 | element 4 |
| 7 | -40.24 | 0.1 | air |  |
| 8 | 364.823 | 5.61 | 1.7859 / 44.2 | element 5 |
| 9 | -87.502 | d9 | air |  |
| 10 | -96.89 | 4.5 | 1.783 / 36.1 | element 6 |
| 11 | -57.492 | 8.46 | air |  |
| 12 | -47.87 | 3 | 1.6393 / 44.9 | element 7 |
| 13 | -157.202 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 73.9 | mm | 0.296 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting, with an image as large as the object. The object distance is
  calculated from that.
