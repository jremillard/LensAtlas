# Wide-angle lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-3
- source: US4747676A
- example: Example 3, in text.md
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
| 1 | 100 | 2.8 | 30.2 | infinity | 0 | 26.9 | 102.745236 |
| 2 | not given | not given | not given | 2025.504748 | -0.05 | 26.65 | 107.982482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.658 | 4.19 | 1.713 / 53.8 | element 1 |
| 2 | 44.519 | 27.78 | air |  |
| 3 | -72.643 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -164.786 | 2.12 | air |  |
| 5 | -807.72 | 12.91 | 1.7725 / 49.7 | element 3 |
| 6 | -88.032 | 8.62 | air |  |
| 7 | 62.425 | 11.77 | 1.7495 / 35.3 | element 4 |
| 8 | 277.121 | d8 | air |  |
| 9 | -207.277 | 5.23 | 1.80518 / 25.4 | element 5 |
| 10 | 64.733 | 3.06 | air |  |
| 11 | 941.65 | 6.38 | 1.7725 / 49.7 | element 6 |
| 12 | -64.264 | 0.34 | air |  |
| 13 | 51.815 | 7.19 | 1.65844 / 50.9 | element 7 |
| 14 | 62.775 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_element1 | focal length of element 1 in air |  | -127.5 | mm | 1.02 | printed | lens table of Example 3 in text.md |
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.005 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the setting for a magnification of 1/20. Its object distance is not printed; it is
  calculated from the magnification.
