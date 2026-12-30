# Camera lens, 10 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-10
- source: US4764000A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 92.8 to 100
- f_number: 2.83
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 10 elements with spherical surfaces only. The focal length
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.83 | not given | infinity | 0 | 6 | 22 | 37.443923 |
| 2 | 98.5 | not given | not given | 258.9 | -0.5 | 13.39 | 14.62 | 74.343391 |
| 3 | 92.8 | not given | not given | 161.6 | -1 | 27.66 | 0.35 | 99.271249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 342.425 | 3.7 | 1.58913 / 61.11 | element 1 |
| 2 | -151.492 | 0.15 | air |  |
| 3 | 36.925 | 5.5 | 1.6968 / 56.47 | element 2 |
| 4 | 170.158 | 0.15 | air |  |
| 5 | 28.844 | 5.3 | 1.72 / 50.31 | element 3 |
| 6 | 160.89 | 0.35 | air |  |
| 7 | 233.478 | 2.5 | 1.80741 / 31.59 | element 4 |
| 8 | 21.069 | d8 | air |  |
| 9 | -194.459 | 1.5 | 1.7725 / 49.77 | element 5 |
| 10 | 62.842 | 8 | air |  |
| 11 | -34.816 | 3.5 | 1.67339 / 29.25 | element 6 |
| 12 | -23.916 | 1.56 | air |  |
| 13 | -21.561 | 3 | 1.7725 / 49.77 | element 7 |
| 14 | -26.074 | d14 | air |  |
| 15 | -25.404 | 2.5 | 1.80741 / 31.59 | element 8 |
| 16 | -39.307 | 0.15 | air |  |
| 17 | -73.144 | 3.5 | 1.5168 / 64.12 | element 9 |
| 18 | -31.941 | 0.15 | air |  |
| 19 | 65.787 | 3 | 1.5168 / 64.12 | element 10 |
| 20 | 607.223 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 98.5 | mm | 0.394 | printed | lens table of Embodiment 10 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 92.8 | mm | 0.371 | printed | lens table of Embodiment 10 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
- Misprint: the patent prints the spaces 13.39 and 27.66 for 1/2 and 14.62 and 0.35 for 1/1. The two
  in the middle are exchanged: only in the order used here, 13.39 and 14.62 for 1/2 and 27.66 and
  0.35 for 1/1, the printed focal lengths and magnifications follow, to 0.1 %.
