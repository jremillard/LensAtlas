# Camera lens, 9 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-6
- source: US4764000A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 94.5 to 101.4
- f_number: 2.83
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 9 elements with spherical surfaces only. The focal length
is 100 mm at f/2.83. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d12 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.83 | not given | infinity | 0 | 5.5 | 24 | 49.798541 |
| 2 | 101.4 | not given | not given | 266.6 | -0.5 | 18.54 | 16.55 | 81.398998 |
| 3 | 94.5 | not given | not given | 167.4 | -1 | 27.94 | 1.56 | 119.665874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1678.865 | 3.5 | 1.618 / 63.45 | element 1 |
| 2 | -133.505 | 0.15 | air |  |
| 3 | 41.012 | 3.6 | 1.7725 / 49.77 | element 2 |
| 4 | 88.521 | 0.15 | air |  |
| 5 | 29.608 | 5.2 | 1.7725 / 49.77 | element 3 |
| 6 | 125.483 | 0.11 | air |  |
| 7 | 140.816 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 21.666 | d8 | air |  |
| 9 | 7721.406 | 1.8 | 1.6968 / 56.47 | element 5 |
| 10 | 67.239 | 7.8 | air |  |
| 11 | -27.191 | 3.5 | 1.834 / 37.05 | element 6 |
| 12 | -27.737 | d12 | air |  |
| 13 | -26.855 | 2.5 | 1.80741 / 31.59 | element 7 |
| 14 | -35.426 | 0.15 | air |  |
| 15 | -54.306 | 3.2 | 1.618 / 63.45 | element 8 |
| 16 | -36.698 | 0.15 | air |  |
| 17 | 115.51 | 3.6 | 1.618 / 63.45 | element 9 |
| 18 | -266.613 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 101.4 | mm | 0.406 | printed | lens table of Embodiment 6 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 94.5 | mm | 0.378 | printed | lens table of Embodiment 6 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
