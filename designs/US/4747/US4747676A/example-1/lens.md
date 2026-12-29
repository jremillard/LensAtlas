# Wide-angle lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-1
- source: US4747676A
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program
- magnification: -0.05

## Description

A wide-angle lens by Asashi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle seven-element
lens system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8,
with a half field of 30.2 degrees, at a magnification of -0.05. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 30.2 | infinity | 0 | 29.05 | 97.320799 |
| 2 | not given | not given | not given | 2030.288767 | -0.05 | 28.85 | 102.458623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.694 | 4.19 | 1.62041 / 60.3 | element 1 |
| 2 | 40.957 | 25.41 | air |  |
| 3 | -78.203 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -174.219 | 2.26 | air |  |
| 5 | -202.514 | 12.95 | 1.7725 / 49.7 | element 3 |
| 6 | -84.758 | 0.39 | air |  |
| 7 | 63.494 | 11.77 | 1.8061 / 40.9 | element 4 |
| 8 | 282.74 | d8 | air |  |
| 9 | -182.342 | 5.23 | 1.80518 / 25.4 | element 5 |
| 10 | 68.63 | 2.54 | air |  |
| 11 | 434.174 | 6.4 | 1.7725 / 49.7 | element 6 |
| 12 | -62.338 | 0.36 | air |  |
| 13 | 49.062 | 7.19 | 1.71736 / 29.5 | element 7 |
| 14 | 55.98 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_element1 | focal length of element 1 in air |  | -150.8 | mm | 1.21 | printed | lens table of Example 1 in text.md |
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.005 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the setting for a magnification of 1/20. Its object distance is not printed; it is
  calculated from the magnification.
