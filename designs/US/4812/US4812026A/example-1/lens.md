# Telephoto lens, 9 elements, 100 mm, f/4.5

- lens: US4812026A/example-1
- source: US4812026A
- example: Example 1, in text.md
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
| 1 | 100 | 4.5 | 4.1 | infinity | 0 | 1.38 | 13.79 | 20.759582 |
| 2 | not given | not given | not given | 624.419688 | -0.1667 | 5.37 | 13.79 | 16.738528 |
| 3 | not given | not given | not given | 620.332986 | -0.1667 | 4.89 | 10.28 | 20.744542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.701 | 4.11 | 1.497 / 81.6 | element 1 |
| 2 | 138.854 | 0.39 | air |  |
| 3 | 23.813 | 2.63 | 1.497 / 81.6 | element 2 |
| 4 | 51.454 | 8.06 | air |  |
| 5 | -77.251 | 1.09 | 1.834 / 37.2 | element 3 |
| 6 | 12.833 | 0.18 | air |  |
| 7 | 11.341 | 3.62 | 1.497 / 81.6 | element 4 |
| 8 | -82.282 | 4.46 | air |  |
| 9 | 14.271 | 3.17 | 1.62004 / 36.3 | element 5 |
| 10 | -10.191 | 0.86 | 1.7859 / 44.2 | element 6 |
| 11 | 35.286 | d11 | air |  |
| 12 | -236.315 | 1.55 | 1.834 / 37.2 | element 7 |
| 13 | -10.636 | 0.69 | 1.7725 / 49.6 | element 8 |
| 14 | 13.382 | d14 | air |  |
| 15 | 21.701 | 1.55 | 1.56444 / 43.8 | element 9 |
| 16 | 58.77 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.75 | mm | 0.083 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.1667 |  | 0.00167 | printed | lens table of Example 1 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.1667 |  | 0.00167 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Positions 2 and 3 are two ways to focus on a near object at a magnification of 1/6: by moving the
  whole third lens group (position 2, printed fB 16.77) or only its cemented negative lens (position
  3, printed fB 20.75). The object distances are not printed; they are calculated from the
  magnification.
