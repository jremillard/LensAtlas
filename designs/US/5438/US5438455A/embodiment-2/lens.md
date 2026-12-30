# Camera lens, 10 elements, 490 mm, f/4.08

- lens: US5438455A/embodiment-2
- source: US5438455A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 490
- f_number: 4.08
- half_field_deg: not given
- magnification: -0.1102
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
| 1 | 490 | 4.08 | not given | infinity | 0 | 7.7131 | 13.0823 | 115.204936 |
| 2 | not given | not given | not given | 4617.3006 | -0.1102 | 15.1604 | 5.635 | 115.204584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.931 | 18.4 | 1.49782 / 82.6 | element 1 |
| 2 | -483.797 | 0.5 | air |  |
| 3 | 153.844 | 14.5 | 1.49782 / 82.6 | element 2 |
| 4 | -2187.02 | 4.1 | air |  |
| 5 | -583.446 | 5.8 | 1.7495 / 35.2 | element 3 |
| 6 | 315.144 | 57.9 | air |  |
| 7 | 114.678 | 4.7 | 1.6968 / 55.6 | element 4 |
| 8 | 51.327 | 15 | 1.59319 / 67.9 | element 5 |
| 9 | 231.972 | d9 | air |  |
| 10 | -1017.171 | 3.7 | 1.77279 / 49.4 | element 6 |
| 11 | 112.771 | 10 | air |  |
| 12 | -323.225 | 6.5 | 1.84666 / 23.8 | element 7 |
| 13 | -75.897 | 3.3 | 1.6935 / 53.8 | element 8 |
| 14 | 159.335 | d14 | air |  |
| 15 | 612.718 | 7.6 | 1.49782 / 82.6 | element 9 |
| 16 | -75.056 | 4 | 1.68893 / 31.1 | element 10 |
| 17 | -104.451 | 88.7 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 490 | mm | 1.96 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 115.204 | mm | 0.461 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1102 |  | 0.0011 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 115.204 | mm | 0.461 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting. Object distance, magnification and spaces are printed.
- Stop: the text says that the stop lies between the last lens and the filter, in the space behind
  surface 17. No distance is printed.
