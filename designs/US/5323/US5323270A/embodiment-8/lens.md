# Camera lens, 11 elements, 294 mm, f/2.9

- lens: US5323270A/embodiment-8
- source: US5323270A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 294
- f_number: 2.9
- half_field_deg: not given
- magnification: -0.1418
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 11
elements with spherical surfaces only. The focal length is 294 mm at f/2.9. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20, the last one.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d9 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 294 | 2.9 | not given | infinity | 0 | 34.6628 | 5.134 | 15.8406 | 113.42931 |
| 2 | not given | not given | not given | 2228.5485 | -0.1418 | 34.6628 | 16.0229 | 4.9517 | 113.428988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.124 | 14.4 | 1.49782 / 82.6 | element 1 |
| 2 | 9945 | 0.3 | air |  |
| 3 | 121.736 | 16.8 | 1.49782 / 82.6 | element 2 |
| 4 | -410.068 | 4.1 | air |  |
| 5 | -335.183 | 4.7 | 1.7495 / 35.2 | element 3 |
| 6 | 480.374 | d6 | air |  |
| 7 | 105.825 | 3.5 | 1.6968 / 55.6 | element 4 |
| 8 | 35.452 | 14.4 | 1.59319 / 67.9 | element 5 |
| 9 | 180.758 | d9 | air |  |
| 10 | -9945 | 6.6 | 1.80384 / 33.9 | element 6 |
| 11 | -80.453 | 2.3 | 1.58913 / 61 | element 7 |
| 12 | 119.561 | 5.1 | air |  |
| 13 | -172.119 | 2.3 | 1.67025 / 57.5 | element 8 |
| 14 | 65.626 | d14 | air |  |
| 15 | 153.713 | 7.6 | 1.49782 / 82.6 | element 9 |
| 16 | -70.534 | 2.5 | air |  |
| 17 | -54.182 | 2.3 | 1.80458 / 25.5 | element 10 |
| 18 | -174.411 | 9.4 | air |  |
| 19 | -280.977 | 5.4 | 1.74 / 28.2 | element 11 |
| 20 | -67.273 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 294 | mm | 1.18 | printed | lens table of Embodiment 8 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1418 |  | 0.00142 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Image distance 114.1141 (infinity) and 114.114.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop lies on the image side of the third lens unit, without a
  distance. Here it is put at the last surface.
- The printed image distance is 0.69 mm longer than the calculated one, about as much as a filter of
  2 mm would add, as in the first embodiments. The table has no filter.
