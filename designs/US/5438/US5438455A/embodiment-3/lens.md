# Camera lens, 10 elements, 490 mm, f/4.08

- lens: US5438455A/embodiment-3
- source: US5438455A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 490
- f_number: 4.08
- half_field_deg: not given
- magnification: -0.1113
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focus telephoto lens for an auto focus
camera". It has 10 elements with spherical surfaces only. The focal length is 490 mm at f/4.08. The
table gives 2 positions.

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
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 490 | 4.08 | not given | infinity | 0 | 7.5309 | 15.9293 | 116.170337 |
| 2 | not given | not given | not given | 4602.5662 | -0.1113 | 17.2611 | 6.1991 | 116.169803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.425 | 17.1 | 1.49782 / 82.6 | element 1 |
| 2 | -529.091 | 0.3 | air |  |
| 3 | 163.531 | 14.1 | 1.49782 / 82.6 | element 2 |
| 4 | -2301.908 | 3.5 | air |  |
| 5 | -721.003 | 6.2 | 1.7495 / 35.2 | element 3 |
| 6 | 333.98 | 65.8 | air |  |
| 7 | 129.628 | 4.7 | 1.6968 / 55.6 | element 4 |
| 8 | 58.509 | 15 | 1.59319 / 67.9 | element 5 |
| 9 | 230.175 | d9 | air |  |
| 10 | -2322.024 | 3.7 | 1.5168 / 64.1 | element 6 |
| 11 | 118.408 | 12.9 | air |  |
| 12 | -304.262 | 5.5 | 1.84666 / 23.8 | element 7 |
| 13 | -90.946 | 3.3 | 1.6935 / 53.8 | element 8 |
| 14 | 136.918 | d14 | air |  |
| 15 | 437.377 | 7.5 | 1.49782 / 82.6 | element 9 |
| 16 | -84.574 | 4 | 1.68893 / 31.1 | element 10 |
| 17 | -117.15 | 92.2 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 490 | mm | 1.96 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 116.1735 | mm | 0.465 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1113 |  | 0.00111 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 116.1735 | mm | 0.465 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop lies between the last lens and the filter, in the space behind
  surface 17. No distance is printed.
