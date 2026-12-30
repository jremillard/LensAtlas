# Camera lens, 10 elements, 100 mm, f/2.9

- lens: US4764000A/embodiment-1
- source: US4764000A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 94.3 to 104.6
- f_number: 2.9
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 10 elements with spherical surfaces only. The focal length
is 100 mm at f/2.9. The table gives 3 positions.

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
| 1 | 100 | 2.9 | not given | infinity | 0 | 6 | 22 | 45.027702 |
| 2 | 104.6 | not given | not given | 260.3 | -0.5 | 15.34 | 20.13 | 74.93176 |
| 3 | 94.3 | not given | not given | 159.1 | -1 | 27.1 | 0.9 | 105.274149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260.15 | 3.7 | 1.5168 / 64.12 | element 1 |
| 2 | -133.407 | 0.15 | air |  |
| 3 | 35.892 | 4.3 | 1.6935 / 51.83 | element 2 |
| 4 | 153.53 | 0.15 | air |  |
| 5 | 26.981 | 4.7 | 1.72 / 50.31 | element 3 |
| 6 | 115.553 | 0.35 | air |  |
| 7 | 141.603 | 2.5 | 1.80741 / 31.59 | element 4 |
| 8 | 19.816 | d8 | air |  |
| 9 | -156.251 | 1.5 | 1.7725 / 49.77 | element 5 |
| 10 | 63.457 | 8 | air |  |
| 11 | -32.371 | 3.5 | 1.67339 / 29.25 | element 6 |
| 12 | -24.084 | 1.42 | air |  |
| 13 | -21.908 | 3 | 1.7725 / 49.77 | element 7 |
| 14 | -25.98 | d14 | air |  |
| 15 | -24.946 | 2.5 | 1.80741 / 31.59 | element 8 |
| 16 | -38.122 | 0.15 | air |  |
| 17 | -84.095 | 3.5 | 1.5168 / 64.12 | element 9 |
| 18 | -31.289 | 0.15 | air |  |
| 19 | 74.84 | 3 | 1.5168 / 64.12 | element 10 |
| 20 | -21276.576 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 104.6 | mm | 0.418 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 94.3 | mm | 0.377 | printed | lens table of Embodiment 1 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
- Misprint: the patent prints the spaces 15.34 and 27.1 for 1/2 and 20.13 and 0.9 for 1/1. The two
  in the middle are exchanged: only in the order used here, 15.34 and 20.13 for 1/2 and 27.1 and 0.9
  for 1/1, the printed focal lengths and magnifications follow, to 0.1 %.
