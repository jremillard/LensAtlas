# Camera lens, 10 elements, 55.7 mm, f/1.44

- lens: US8873159B2/embodiment-3
- source: US8873159B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 55.7
- f_number: 1.44
- half_field_deg: 14.475
- magnification: -0.0333 to -0.1626
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 10
elements with spherical surfaces only. The focal length is 55.7 mm at f/1.44, with a half field of
14.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d11 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.7 | 1.44 | 14.475 | infinity | 0 | 2 | 11.246 | -0.004106 |
| 2 | not given | not given | not given | 1690.36 | -0.0333 | 3.321 | 9.925 | -0.003946 |
| 3 | not given | not given | not given | 360.974 | -0.1626 | 8.82 | 4.426 | -0.00315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.353 | 5.47 | 1.8042 / 46.5 | element 1 |
| 2 | -131.514 | 0.1 | air |  |
| 3 | 38.642 | 5.13 | 1.6968 / 55.5 | element 2 |
| 4 | 101.515 | 3.76 | air |  |
| 5 | -84.219 | 1.7 | 1.76182 / 26.6 | element 3 |
| 6 | 25.468 | 0.11 | air |  |
| 7 | 25.805 | 8.73 | 1.85135 / 40.1 | element 4 |
| 8 | -102.73 | d8 | air |  |
| 9 | 185.666 | 4.99 | 1.84666 / 23.8 | element 5 |
| 10 | -30.289 | 1.2 | 1.83481 / 42.7 | element 6 |
| 11 | 27.223 | d11 | air |  |
| 12 | infinity | 3.44 | air | stop |
| 13 | -25.977 | 4 | 1.72825 / 28.3 | element 7 |
| 14 | 26.385 | 5.48 | 1.883 / 40.8 | element 8 |
| 15 | -34.444 | 1.95 | air |  |
| 16 | 45.552 | 4.72 | 1.83481 / 42.7 | element 9 |
| 17 | -53.119 | 1.13 | air |  |
| 18 | -32.934 | 1.4 | 1.6398 / 34.6 | element 10 |
| 19 | -71583.423 | 19.18 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.7 | mm | 0.223 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.0333 |  | 0.000333 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnifications without sign, as 1/30 and 0.153. The third does not belong to
  its object distance of 360.974: that gives 0.1626, with the image exactly at the printed place.
