# Macro lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-6
- source: US4772108A
- example: Example 6, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.1 degrees, at a magnification of -1. The table gives 2 positions.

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
| 1 | 100 | 2.8 | 23.1 | infinity | 0 | 4.604 | 80.893888 |
| 2 | not given | not given | not given | 117.375961 | -1 | 48.094 | 116.475682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.828 | 3.454 | 1.51633 / 64.1 | element 1 |
| 2 | 44.285 | 19.812 | air |  |
| 3 | 68.78 | 13.825 | 1.804 / 46.6 | element 2 |
| 4 | -245.218 | 17.598 | air |  |
| 5 | -77.287 | 3.99 | 1.54072 / 47.2 | element 3 |
| 6 | 68.832 | 4.612 | air |  |
| 7 | -74.277 | 3.747 | 1.68893 / 31.1 | element 4 |
| 8 | 72.78 | 9.193 | 1.72916 / 54.7 | element 5 |
| 9 | -52.946 | 0.462 | air |  |
| 10 | 106.167 | 5.251 | 1.72916 / 54.7 | element 6 |
| 11 | -233.65 | d11 | air |  |
| 12 | -276.552 | 2.925 | 1.79952 / 42.2 | element 7 |
| 13 | 83.797 | 18.704 | air |  |
| 14 | 173.549 | 10.327 | 1.717 / 47.9 | element 8 |
| 15 | -114.597 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 6 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of 1. Its object distance is not printed; it is
  calculated from the magnification.
