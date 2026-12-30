# Camera lens, 8 elements, 50.4 mm, f/2.55

- lens: US4807983A/example-5
- source: US4807983A
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 50.4
- f_number: 2.55
- half_field_deg: 23.25
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 50.4 mm at f/2.55, with a half field of 23.25 degrees. The table gives 2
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
| 1 | 50.4 | 2.55 | 23.25 | infinity | 0 | 4.2 | 0.8 | 0.8 | 40.362157 |
| 2 | not given | not given | not given | 74.281573 | -1 | 10.6 | 24.1 | 26.1 | 40.308462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -325.25 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | -59.14 | 0.15 | air |  |
| 3 | 21.27 | 3.24 | 1.7725 / 49.6 | element 2 |
| 4 | 77.63 | 0.97 | air |  |
| 5 | -133.47 | 1.5 | 1.60562 / 43.7 | element 3 |
| 6 | 18.75 | d6 | air |  |
| 7 | infinity | 3.8 | air | stop |
| 8 | -16.41 | 1.67 | 1.7552 / 27.5 | element 4 |
| 9 | -59.43 | 3.65 | 1.7725 / 49.6 | element 5 |
| 10 | -19.4 | 0.15 | air |  |
| 11 | -258.63 | 2.4 | 1.7725 / 49.6 | element 6 |
| 12 | -40.59 | d12 | air |  |
| 13 | 150.63 | 1.9 | 1.65844 / 50.9 | element 7 |
| 14 | -899.48 | d14 | air |  |
| 15 | 62.71 | 1.75 | 1.62299 / 58.2 | element 8 |
| 16 | 43.02 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | lens table of Example 5 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -1 |  | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting at 1/1, with the printed spaces. The stop moves with the second
  unit. The near object distance is not printed. It is calculated from the printed magnification.
