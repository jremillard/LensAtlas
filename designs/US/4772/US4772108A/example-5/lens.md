# Macro lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-5
- source: US4772108A
- example: Example 5, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
22.8 degrees, at a magnification of -1. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 22.8 | infinity | 0 | 5.585 | 72.148301 |
| 2 | not given | not given | not given | 119.801007 | -1 | 44.037 | 91.958677 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.98 | 3.284 | 1.58913 / 61 | element 1 |
| 2 | 40.997 | 10.249 | air |  |
| 3 | 71.953 | 8.506 | 1.7859 / 44.2 | element 2 |
| 4 | -187.467 | 18.672 | air |  |
| 5 | -51.121 | 2.983 | 1.57501 / 41.5 | element 3 |
| 6 | 114.182 | 4.007 | air |  |
| 7 | -112.819 | 2.983 | 1.6668 / 33 | element 4 |
| 8 | 58.57 | 8.432 | 1.72916 / 54.7 | element 5 |
| 9 | -51.878 | 0.195 | air |  |
| 10 | 196.453 | 4.854 | 1.713 / 53.8 | element 6 |
| 11 | -95.716 | d11 | air |  |
| 12 | -779.226 | 3.253 | 1.83481 / 42.7 | element 7 |
| 13 | 63.289 | 21.278 | air |  |
| 14 | 119.578 | 12.849 | 1.54072 / 47.2 | element 8 |
| 15 | -98.551 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of 1. Its object distance is not printed; it is
  calculated from the magnification.
