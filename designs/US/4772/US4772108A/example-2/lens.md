# Macro lens, 7 elements, 100 mm, f/2.8

- lens: US4772108A/example-2
- source: US4772108A
- example: Example 2, in text.md
- type: macro lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.5 degrees, at a magnification of -1. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 23.5 | infinity | 0 | 3.594 | 81.718423 |
| 2 | not given | not given | not given | 125.176563 | -1 | 27.211 | 152.573163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.873 | 9.75 | 1.49782 / 66.8 | element 1 |
| 2 | 43.477 | 13.732 | air |  |
| 3 | 62.722 | 8.014 | 1.8074 / 35.4 | element 2 |
| 4 | -215.387 | 7.954 | air |  |
| 5 | -71.67 | 2.923 | 1.61293 / 37 | element 3 |
| 6 | 54.69 | 8.295 | air |  |
| 7 | 120.916 | 2.925 | 1.80518 / 25.4 | element 4 |
| 8 | 41.135 | 18.511 | 1.816 / 46.6 | element 5 |
| 9 | -71.21 | d9 | air |  |
| 10 | -302.246 | 2.923 | 1.8044 / 39.6 | element 6 |
| 11 | 74.911 | 16.856 | air |  |
| 12 | 173.055 | 10.392 | 1.734 / 51.5 | element 7 |
| 13 | -97.273 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of 1. Its object distance is not printed; it is
  calculated from the magnification.
