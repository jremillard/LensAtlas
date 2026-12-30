# Camera lens, 8 elements, 51.6 mm, f/2.55

- lens: US4807983A/example-2
- source: US4807983A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 51.6
- f_number: 2.55
- half_field_deg: 22.75
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 51.6 mm at f/2.55, with a half field of 22.75 degrees. The table gives 2
positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 2.55 | 22.75 | infinity | 0 | 6.05 | 0.88 | 4.15 | 39.052681 |
| 2 | not given | not given | not given | 79.498175 | -1 | 8.36 | 23.97 | 27.25 | 39.249964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.43 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | -82.08 | 0.15 | air |  |
| 3 | 22.17 | 2.85 | 1.7859 / 44.2 | element 2 |
| 4 | 59.58 | 0.99 | air |  |
| 5 | -612.18 | 1.46 | 1.60342 / 38 | element 3 |
| 6 | 18.19 | d6 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -15.32 | 2.52 | 1.68893 / 31.1 | element 4 |
| 9 | -139.61 | 3.5 | 1.713 / 53.8 | element 5 |
| 10 | -19.62 | 0.15 | air |  |
| 11 | 352.18 | 2.98 | 1.7725 / 49.6 | element 6 |
| 12 | -39.98 | d12 | air |  |
| 13 | 45.82 | 1.6 | 1.60311 / 60.7 | element 7 |
| 14 | 32.95 | d14 | air |  |
| 15 | 444.57 | 1.8 | 1.48749 / 70.2 | element 8 |
| 16 | -607.46 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -1 |  | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting at 1/1, with the printed spaces. The stop moves with the second
  unit. The near object distance is not printed. It is calculated from the printed magnification.
