# Camera lens, 10 elements, 392.3 mm, f/3.6

- lens: US5323270A/embodiment-10
- source: US5323270A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 392.3
- f_number: 3.6
- half_field_deg: not given
- magnification: -0.1325
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 10
elements with spherical surfaces only. The focal length is 392.3 mm at f/3.6. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19, the last one.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 392.3 | 3.6 | not given | infinity | 0 | 40.1391 | 29.1828 | 152.904689 |
| 2 | not given | not given | not given | 3159.0217 | -0.1325 | 53.3498 | 15.9721 | 152.904291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.626 | 17 | 1.49782 / 82.6 | element 1 |
| 2 | -450.322 | 0.1 | air |  |
| 3 | 155.975 | 16.6 | 1.49782 / 82.6 | element 2 |
| 4 | -1200.804 | 10.1 | air |  |
| 5 | -343.155 | 5.2 | 1.75692 / 31.6 | element 3 |
| 6 | 365.182 | 30.6654 | air |  |
| 7 | 556.699 | 3.5 | 1.49782 / 82.6 | element 4 |
| 8 | -2128.032 | d8 | air |  |
| 9 | -550 | 5.7 | 1.79504 / 28.6 | element 5 |
| 10 | -74.26 | 2.5 | 1.6935 / 53.7 | element 6 |
| 11 | 500.868 | 3.8 | air |  |
| 12 | -215.246 | 2.5 | 1.6935 / 53.7 | element 7 |
| 13 | 88.051 | d13 | air |  |
| 14 | -395.116 | 7.6 | 1.49782 / 82.6 | element 8 |
| 15 | -59.883 | 2.5 | air |  |
| 16 | -63.588 | 2.3 | 1.80458 / 25.5 | element 9 |
| 17 | -99.507 | 2.6 | air |  |
| 18 | -404.339 | 5.4 | 1.74 / 28.2 | element 10 |
| 19 | -130.987 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 392.3 | mm | 1.57 | printed | lens table of Embodiment 10 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1325 |  | 0.00133 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Image distance 153.591.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop lies on the image side of the third lens unit, without a
  distance. Here it is put at the last surface.
- The printed image distance is 0.69 mm longer than the calculated one, about as much as a filter of
  2 mm would add, as in the first embodiments. The table has no filter.
