# Camera lens, 8 elements, 51 mm, f/2.55

- lens: US4807983A/example-3
- source: US4807983A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 51
- f_number: 2.55
- half_field_deg: 23
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 51 mm at f/2.55, with a half field of 23 degrees. The table gives 2 positions.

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
| 1 | 51 | 2.55 | 23 | infinity | 0 | 6.05 | 0.88 | 4.15 | 38.197229 |
| 2 | not given | not given | not given | 76.297351 | -1 | 7.43 | 30.83 | 18.71 | 35.192725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.99 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | -81.05 | 0.15 | air |  |
| 3 | 22.26 | 2.85 | 1.7859 / 44.2 | element 2 |
| 4 | 64.33 | 0.99 | air |  |
| 5 | -365 | 1.46 | 1.60342 / 38 | element 3 |
| 6 | 17.73 | d6 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -15.38 | 2.52 | 1.68893 / 31.1 | element 4 |
| 9 | -192.63 | 3.5 | 1.713 / 53.8 | element 5 |
| 10 | -19.8 | 0.15 | air |  |
| 11 | 230.27 | 2.98 | 1.7725 / 49.6 | element 6 |
| 12 | -38.91 | d12 | air |  |
| 13 | 98.76 | 1.6 | 1.51633 / 64.1 | element 7 |
| 14 | 33.67 | d14 | air |  |
| 15 | 57.93 | 2.5 | 1.48749 / 70.2 | element 8 |
| 16 | 197.1 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.0 | mm | 0.204 | printed | lens table of Example 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -1 |  | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting at 1/1, with the printed spaces. The stop moves with the second
  unit. The near object distance is not printed. It is calculated from the printed magnification.
