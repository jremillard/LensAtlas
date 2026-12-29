# Macro lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-7
- source: US4772108A
- example: Example 7, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.2 degrees, at a magnification of -1. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 23.2 | infinity | 0 | 3.709 | 72.147403 |
| 2 | not given | not given | not given | 125.035684 | -1 | 33.42 | 118.616603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.392 | 4.114 | 1.51118 / 51 | element 1 |
| 2 | 39.413 | 13.513 | air |  |
| 3 | 60.604 | 8.038 | 1.834 / 37.2 | element 2 |
| 4 | -207.927 | 7.486 | air |  |
| 5 | -100.197 | 9.347 | 1.57501 / 41.5 | element 3 |
| 6 | 44.565 | 5.34 | air |  |
| 7 | 84.743 | 2.925 | 1.72825 / 28.5 | element 4 |
| 8 | 32.332 | 24.146 | 1.72916 / 54.7 | element 5 |
| 9 | -63.818 | d9 | air |  |
| 10 | -636.676 | 2.925 | 1.762 / 40.1 | element 6 |
| 11 | 62.718 | 3.585 | air |  |
| 12 | -449.029 | 2.925 | 1.6727 / 32.1 | element 7 |
| 13 | 898.57 | 15.56 | air |  |
| 14 | 155.152 | 8.015 | 1.804 / 46.6 | element 8 |
| 15 | -120.273 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 7 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of 1. Its object distance is not printed; it is
  calculated from the magnification.
