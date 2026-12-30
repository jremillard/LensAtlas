# Camera lens, 10 elements, 294 mm, f/2.9

- lens: US5323270A/embodiment-3
- source: US5323270A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 294
- f_number: 2.9
- half_field_deg: not given
- magnification: -0.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 10
elements with spherical surfaces only. The focal length is 294 mm at f/2.9. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18, the front of the filter.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 294 | 2.9 | not given | infinity | 0 | 3.9816 | 16.8403 | 72.915695 |
| 2 | not given | not given | not given | 2423.7514 | -0.13 | 14.8725 | 5.9493 | 72.917874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.233 | 12.2 | 1.49782 / 82.6 | element 1 |
| 2 | -1806.226 | 0.1 | air |  |
| 3 | 98.943 | 19.3 | 1.49782 / 82.6 | element 2 |
| 4 | -385.6 | 0.78 | air |  |
| 5 | -403.319 | 4.6 | 1.7495 / 35.2 | element 3 |
| 6 | 301.384 | 39.94 | air |  |
| 7 | 83.928 | 3.1 | 1.76684 / 46.8 | element 4 |
| 8 | 45.936 | 12.5 | 1.4645 / 65.7 | element 5 |
| 9 | 220.022 | d9 | air |  |
| 10 | 161.322 | 8.4 | 1.6727 / 32.2 | element 6 |
| 11 | -90.593 | 2.3 | 1.50137 / 56.4 | element 7 |
| 12 | 62.128 | 6.31 | air |  |
| 13 | -104.466 | 2.3 | 1.58267 / 46.4 | element 8 |
| 14 | 66.096 | d14 | air |  |
| 15 | 112.382 | 8.2 | 1.53172 / 49 | element 9 |
| 16 | -64.652 | 2.2 | 1.80384 / 33.9 | element 10 |
| 17 | -98.465 | 40.4 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 294.0 | mm | 1.18 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.13 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop is immediately in front of the filter.
