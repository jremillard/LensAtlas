# Camera lens, 9 elements, 59 mm, f/2.06

- lens: US8547645B2/embodiment-3
- source: US8547645B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 59
- f_number: 2.06
- half_field_deg: 13.55
- magnification: -0.5 to -0.976
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system". It has 9 elements with
spherical surfaces only. The focal length is 59 mm at f/2.06, with a half field of 13.55 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 59 | 2.06 | 13.55 | infinity | 0 | 10.1333 | 1.06 | 35.0483 | 1.000055 |
| 2 | not given | not given | not given | 147.3272 | -0.5 | 15.9676 | 11.0755 | 57.8583 | 1.000158 |
| 3 | not given | not given | not given | 93.2963 | -0.976 | 5.4861 | 24.1514 | 76.6843 | 1.000339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.004 | 3.68 | 1.757 / 47.7 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 31.912 | 3.75 | 1.883 / 40.8 | element 2 |
| 4 | 42.82 | 1.9 | air |  |
| 5 | 172.793 | 1.76 | 1.6727 / 32.2 | element 3 |
| 6 | 25.94 | d6 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -21.741 | 1.34 | 1.71736 / 29.5 | element 4 |
| 9 | 130.087 | 4.59 | 1.6779 / 55.5 | element 5 |
| 10 | -70 | 5.1 | 1.734 / 51.1 | element 6 |
| 11 | -32.634 | 0.1 | air |  |
| 12 | 189.443 | 3.27 | 1.834 / 37.3 | element 7 |
| 13 | -68.927 | d13 | air |  |
| 14 | -147.495 | 3 | 1.883 / 40.8 | element 8 |
| 15 | -47.218 | 4.9 | air |  |
| 16 | -35.745 | 1.2 | 1.72825 / 28.3 | element 9 |
| 17 | -78.467 | d17 | air |  |
| 18 | infinity | 3 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 59.0 | mm | 0.236 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.5 |  | 0.05 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the third position "M = -1.0". Its printed spaces and object distance give
  -0.976, with the image exactly at the printed place.
