# Camera lens, 8 elements, 49.98 mm, f/2.8

- lens: US4923292A/example-3
- source: US4923292A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 49.98
- f_number: 2.8
- half_field_deg: 23.4
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 49.98 mm at f/2.8, with a half field of
23.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.945 behind surface 6, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 49.98 | 2.8 | 23.4 | infinity | 0 | 0.75 | 40.042976 |
| 2 | not given | not given | not given | 53.754178 | -1 | 14.25 | 68.745327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.29 | 1.5 | 1.61405 / 55 | element 1 |
| 2 | 26.77 | 11.59 | air |  |
| 3 | 26.134 | 6.01 | 1.60311 / 60.7 | element 2 |
| 4 | 1322.823 | 6.82 | air |  |
| 5 | 16.253 | 3.8 | 1.80518 / 25.4 | element 3 |
| 6 | 12.801 | 11.89 | air |  |
| 7 | -12.939 | 1.2 | 1.69895 / 30.1 | element 4 |
| 8 | 114.481 | 4.7 | 1.6968 / 55.5 | element 5 |
| 9 | -17.651 | 0.05 | air |  |
| 10 | 77.782 | 2.97 | 1.8061 / 40.9 | element 6 |
| 11 | -51.908 | d11 | air |  |
| 12 | 406.012 | 1.3 | 1.6935 / 53.2 | element 7 |
| 13 | 38.351 | 2.72 | air |  |
| 14 | 152.956 | 2.84 | 1.60323 / 42.3 | element 8 |
| 15 | -73.724 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.98 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.04 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -1 |  | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 68.74 | mm | 0.275 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the setting at life size, with the printed space and image distance. The near object
  distance is not printed. It is calculated from the printed magnification.
