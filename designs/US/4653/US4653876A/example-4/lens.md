# Macro lens, 7 elements, 100 mm, f/2.8

- lens: US4653876A/example-4
- source: US4653876A
- example: Example 4, in text.md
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

| position | focal length | F-number | half field (deg) | object distance | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 12.3 | infinity | 4 | 37.557055 |
| 2 | not given | not given | not given | 159.787251 | 57.33 | 37.560491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.983 | 3.88 | 1.7859 / 44.2 | element 1 |
| 2 | 86.7 | 0.2 | air |  |
| 3 | 30.134 | 6.76 | 1.62299 / 58.1 | element 2 |
| 4 | 99.34 | 4.43 | air |  |
| 5 | -413.302 | 3.7 | 1.76182 / 26.6 | element 3 |
| 6 | 27 | 11.4 | air |  |
| 7 | 80.08 | 4.67 | 1.762 / 40.1 | element 4 |
| 8 | -80.08 | d8 | air |  |
| 9 | -42.52 | 3.57 | 1.76182 / 26.6 | element 5 |
| 10 | -34.82 | 13.61 | air |  |
| 11 | -30.398 | 1.92 | 1.72342 / 37.9 | element 6 |
| 12 | 234 | 0.2 | air |  |
| 13 | 79.392 | 4.65 | 1.60342 / 38 | element 7 |
| 14 | -125.054 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.6 | mm | 0.15 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting, with an image as large as the object. The object distance is
  calculated from that.
