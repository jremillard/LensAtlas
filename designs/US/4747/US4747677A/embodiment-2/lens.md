# Telephoto lens, 5 elements, 1 mm, f/2.8

- lens: US4747677A/embodiment-2
- source: US4747677A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.033 to -0.2

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Lens system having aberrations
corrected at near distance focusing". It has 5 elements with spherical surfaces only. The focal
length is 1 mm at f/2.8, at a magnification of -0.033 to -0.2. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d8 | d10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | not given | infinity | 0 | 0.2945 | 0.0471 | 0.348693 |
| 2 | not given | not given | not given | 31.197478 | -0.0333 | 0.2941 | 0.05 | 0.383052 |
| 3 | not given | not given | not given | 11.137676 | -0.1 | 0.2933 | 0.0589 | 0.451937 |
| 4 | not given | not given | not given | 6.096816 | -0.2 | 0.2914 | 0.0648 | 0.557505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4554 | 0.0648 | 1.497 / 81.6 | element 1 |
| 2 | -0.8199 | 0.0383 | air |  |
| 3 | -0.601 | 0.0221 | 1.7995 / 42.2 | element 2 |
| 4 | 1.9918 | 0.0094 | air |  |
| 5 | 0.3461 | 0.053 | 1.497 / 81.6 | element 3 |
| 6 | -2.1432 | d6 | air |  |
| 7 | -0.2528 | 0.0118 | 1.4983 / 65 | element 4 |
| 8 | 0.2091 | d8 | air |  |
| 9 | 0.3721 | 0.0177 | 1.6141 / 55 | element 5 |
| 10 | -0.5505 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.0333 |  | 0.000333 | printed | lens table of Embodiment 2 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.1 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |
| m_4 | magnification, absolute value, object at the given distance | position 4 | 0.2 |  | 0.05 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- A second way to focus, where only d6 changes: by -0.0004, -0.0007 and 0.0003 at the three
  magnifications.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the variable space behind surface 6 is just behind the stop.
- Positions 2 to 4 are settings for a near object, with the printed changes of the two spaces added.
  The object distances are not printed; they are calculated from the magnifications, 1/30, 1/10 and
  1/5. The text prints the last one without its 5; it is named with the aberration figures.
