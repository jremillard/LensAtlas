# Camera lens, 9 elements, 1 mm, f/2

- lens: US4708445A/embodiment-3
- source: US4708445A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.8
- magnification: -0.1 to -0.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio photographic lens
system". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a
half field of 22.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d8 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 22.8 | infinity | 0 | 0.0031 | 0.2045 | 0.762677 |
| 2 | not given | not given | not given | 10.491007 | -0.1 | 0.026 | 0.2061 | 0.860751 |
| 3 | not given | not given | not given | 2.381346 | -0.51 | 0.154 | 0.2045 | 1.277186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1032 | 0.0393 | 1.68893 / 31.08 | element 1 |
| 2 | 0.7024 | 0.0448 | air |  |
| 3 | 3.2065 | 0.063 | 1.713 / 53.84 | element 2 |
| 4 | -1.6032 | d4 | air |  |
| 5 | 0.428 | 0.1259 | 1.7725 / 49.66 | element 3 |
| 6 | 0.9913 | 0.0276 | air |  |
| 7 | -20.4265 | 0.0228 | 1.58144 / 40.75 | element 4 |
| 8 | 0.3847 | d8 | air |  |
| 9 | -0.453 | 0.0214 | 1.6825 / 44.65 | element 5 |
| 10 | 1.756 | 0.1066 | 1.72 / 41.98 | element 6 |
| 11 | -0.6318 | 0.0019 | air |  |
| 12 | -1.2667 | 0.0437 | 1.7725 / 49.66 | element 7 |
| 13 | -0.6228 | 0.0019 | air |  |
| 14 | 2.912 | 0.0763 | 1.7725 / 49.66 | element 8 |
| 15 | -0.5707 | 0.0253 | 1.7552 / 27.51 | element 9 |
| 16 | -3.3913 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1 |  | 0.05 | printed | lens table of Embodiment 3 in text.md |
| m_3 | magnification, object at the given distance | position 3 | -0.51 |  | 0.0051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Positions 2 and 3 are near settings: the spaces are printed for the magnifications. The near
  object distances are not printed. They are calculated from the magnifications.
- Stop: the text says that the stop lies between the second and the third group, without a distance.
  It is the space behind surface 8.
