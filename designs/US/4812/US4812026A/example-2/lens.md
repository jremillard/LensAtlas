# Telephoto lens, 9 elements, 100 mm, f/4.5

- lens: US4812026A/example-2
- source: US4812026A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program
- magnification: -0.167

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 4.1 degrees, at a magnification of -0.167. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 4.1 | infinity | 0 | 1.76 | 14.37 | 20.353171 |
| 2 | not given | not given | not given | 624.624905 | -0.1667 | 6.05 | 14.37 | 16.04709 |
| 3 | not given | not given | not given | 620.403418 | -0.1667 | 5.59 | 10.54 | 20.324256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.539 | 5.01 | 1.497 / 81.6 | element 1 |
| 2 | 666.381 | 0.34 | air |  |
| 3 | 22.968 | 2.73 | 1.497 / 81.6 | element 2 |
| 4 | 43.289 | 4.4 | air |  |
| 5 | -90.062 | 1.02 | 1.79952 / 42.2 | element 3 |
| 6 | 13.29 | 0.22 | air |  |
| 7 | 11.858 | 3.69 | 1.497 / 81.6 | element 4 |
| 8 | -259.715 | 5.95 | air |  |
| 9 | 17.351 | 3.44 | 1.58144 / 40.7 | element 5 |
| 10 | -10.097 | 0.96 | 1.7725 / 49.6 | element 6 |
| 11 | 52.531 | d11 | air |  |
| 12 | -5892.525 | 1.53 | 1.834 / 37.2 | element 7 |
| 13 | -12.608 | 0.66 | 1.7725 / 49.6 | element 8 |
| 14 | 14.221 | d14 | air |  |
| 15 | 20.986 | 1.56 | 1.56138 / 45.2 | element 9 |
| 16 | 40.693 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.34 | mm | 0.0814 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.1667 |  | 0.00167 | printed | lens table of Example 2 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.1667 |  | 0.00167 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Positions 2 and 3 are two ways to focus on a near object at a magnification of 1/6: by moving the
  whole third lens group (position 2, printed fB 16.05) or only its cemented negative lens (position
  3, printed fB 20.34). The object distances are not printed; they are calculated from the
  magnification.
