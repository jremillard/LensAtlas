# Camera lens, 10 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-4
- source: US4764000A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 100 to 110.2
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
| 1 | 100 | 2.83 | not given | infinity | 0 | 5 | 26 | 54.945464 |
| 2 | 110.2 | not given | not given | 258.8 | -0.5 | 22.11 | 18.39 | 83.460305 |
| 3 | 100.8 | not given | not given | 158.1 | -1 | 28.32 | 2.68 | 127.772008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -513.595 | 3.3 | 1.5168 / 64.12 | element 1 |
| 2 | -111.804 | 0.15 | air |  |
| 3 | 43.817 | 3.8 | 1.7725 / 49.77 | element 2 |
| 4 | 115.1 | 0.15 | air |  |
| 5 | 29.711 | 5.4 | 1.7725 / 49.77 | element 3 |
| 6 | 139.24 | 0.35 | air |  |
| 7 | 167.034 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 21.624 | d8 | air |  |
| 9 | 441.998 | 1.8 | 1.6968 / 56.47 | element 5 |
| 10 | 59.565 | 7.5 | air |  |
| 11 | -33.399 | 3.5 | 1.834 / 37.05 | element 6 |
| 12 | -29.518 | 1.2 | air |  |
| 13 | -33.154 | 3 | 1.5168 / 64.12 | element 7 |
| 14 | -50.144 | d14 | air |  |
| 15 | -22.524 | 2.5 | 1.80741 / 31.59 | element 8 |
| 16 | -32.459 | 0.15 | air |  |
| 17 | -70.342 | 3.7 | 1.5168 / 64.12 | element 9 |
| 18 | -28.879 | 0.15 | air |  |
| 19 | 132.768 | 3.2 | 1.5168 / 64.12 | element 10 |
| 20 | -123.724 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 110.2 | mm | 0.441 | printed | lens table of Embodiment 4 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 100.8 | mm | 0.403 | printed | lens table of Embodiment 4 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are the near settings at 1/2 and 1/1. Focal length, object distance and spaces
  are printed.
- Stop: the text says that the diaphragm is normally in the second lens group. Its place is not
  printed.
