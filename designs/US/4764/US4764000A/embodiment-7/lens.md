# Camera lens, 8 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-7
- source: US4764000A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 92.9 to 100
- f_number: 2.83
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 8 elements with spherical surfaces only. The focal length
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.83 | not given | infinity | 0 | 5.4 | 24 | 41.023199 |
| 2 | 98.7 | not given | not given | 269.8 | -0.5 | 17.98 | 14.38 | 75.069312 |
| 3 | 92.9 | not given | not given | 171.4 | -1 | 28.32 | 1.08 | 112.829312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1117.28 | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | -123.05 | 0.15 | air |  |
| 3 | 39.07 | 5 | 1.691 / 54.75 | element 2 |
| 4 | 142.066 | 0.15 | air |  |
| 5 | 26.741 | 5.5 | 1.691 / 54.75 | element 3 |
| 6 | 74.864 | 0.32 | air |  |
| 7 | 93.234 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 20.311 | d8 | air |  |
| 9 | 175.874 | 2.5 | 1.6968 / 56.47 | element 5 |
| 10 | 52.297 | 7.9 | air |  |
| 11 | -26.024 | 3.5 | 1.834 / 37.05 | element 6 |
| 12 | -26.633 | d12 | air |  |
| 13 | -25.989 | 3.5 | 1.80741 / 31.59 | element 7 |
| 14 | -31.51 | 0.15 | air |  |
| 15 | 105.131 | 4 | 1.5168 / 64.2 | element 8 |
| 16 | -90.768 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 98.7 | mm | 0.395 | printed | lens table of Embodiment 7 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 92.9 | mm | 0.372 | printed | lens table of Embodiment 7 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
