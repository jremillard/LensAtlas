# Camera lens, 8 elements, 100 mm, f/4.1

- lens: US4764000A/embodiment-5
- source: US4764000A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 92.1 to 102.8
- f_number: 4.1
- half_field_deg: not given
- magnification: -0.5 to -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 8 elements with spherical surfaces only. The focal length
is 100 mm at f/4.1. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.1 | not given | infinity | 0 | 4 | 32 | 69.685633 |
| 2 | 102.8 | not given | not given | 262.6 | -0.5 | 12.44 | 29.16 | 104.356723 |
| 3 | 92.1 | not given | not given | 166.2 | -1 | 30.46 | 3.54 | 122.634021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.181 | 3.5 | 1.7725 / 49.77 | element 1 |
| 2 | -159.218 | 0.15 | air |  |
| 3 | 46.174 | 4.5 | 1.7725 / 49.77 | element 2 |
| 4 | -129.099 | 0.22 | air |  |
| 5 | -101.893 | 1.5 | 1.74 / 31.72 | element 3 |
| 6 | 41.921 | d6 | air |  |
| 7 | -47.744 | 1.3 | 1.5168 / 64.12 | element 4 |
| 8 | 79.05 | 2.65 | air |  |
| 9 | -35.116 | 3 | 1.834 / 37.05 | element 5 |
| 10 | -27.307 | 1 | air |  |
| 11 | -28.09 | 2 | 1.51472 / 52.15 | element 6 |
| 12 | -32.958 | d12 | air |  |
| 13 | 1108.081 | 1.4 | 1.74 / 31.72 | element 7 |
| 14 | 49.051 | 1.1 | air |  |
| 15 | 52.227 | 5.5 | 1.7725 / 49.77 | element 8 |
| 16 | -100.787 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 102.8 | mm | 1.34 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 92.1 | mm | 1.2 | printed | lens table of Embodiment 5 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
- The printed focal length of position 3 is 1.2 % more than the calculated one, that of position 2
  is 0.9 % more. The magnifications fit. The reason was not found.
