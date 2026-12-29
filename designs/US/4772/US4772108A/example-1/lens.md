# Macro lens, 6 elements, 100 mm, f/2.8

- lens: US4772108A/example-1
- source: US4772108A
- example: Example 1, in text.md
- type: macro lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A macro lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.3 degrees, at a magnification of -1. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 23.3 | infinity | 0 | 4.519 | 72.153277 |
| 2 | not given | not given | not given | 129.518537 | -1 | 17.798 | 153.723637 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.308 | 9.75 | 1.49782 / 66.8 | element 1 |
| 2 | 54 | 13.202 | air |  |
| 3 | 54.598 | 6.491 | 1.83481 / 42.7 | element 2 |
| 4 | -377.813 | 6.293 | air |  |
| 5 | -84.803 | 2.925 | 1.63636 / 35.4 | element 3 |
| 6 | 42.24 | 12.704 | air |  |
| 7 | 77.489 | 5.978 | 1.804 / 46.6 | element 4 |
| 8 | -99.689 | d8 | air |  |
| 9 | -384.029 | 5.464 | 1.80518 / 25.4 | element 5 |
| 10 | 63.526 | 15.6 | air |  |
| 11 | 241.955 | 13.65 | 1.7725 / 49.6 | element 6 |
| 12 | -83.96 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.5 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of 1. Its object distance is not printed; it is
  calculated from the magnification.
