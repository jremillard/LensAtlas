# Telephoto lens, 11 elements, 400 mm, f/2.8

- lens: US4732459A/embodiment-6
- source: US4732459A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 400
- f_number: 2.8
- half_field_deg: 0.7
- magnification: -0.118
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements
with spherical surfaces only. The focal length is 400 mm at f/2.8, with a half field of 0.7 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d13 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 400 | 2.8 | 0.7 | infinity | 0 | 102.683 | 25.175 | 113.884459 |
| 2 | not given | not given | not given | 3643.49415 | -0.118 | 122.483 | 5.375 | 113.51657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 404.62 | 12.4 | 1.49782 / 82.3 | element 1 |
| 2 | -739.128 | 0.5 | air |  |
| 3 | 229.061 | 19 | 1.49782 / 82.3 | element 2 |
| 4 | -576.364 | 6.5 | air |  |
| 5 | -504.589 | 5.7 | 1.7495 / 35.2 | element 3 |
| 6 | 450.293 | 1.6 | air |  |
| 7 | 174.251 | 14.3 | 1.49782 / 82.3 | element 4 |
| 8 | 610.132 | d8 | air |  |
| 9 | 774.302 | 7.5 | 1.79504 / 28.6 | element 5 |
| 10 | -170.747 | 3.4 | 1.51454 / 54.6 | element 6 |
| 11 | 112.007 | 11.2 | air |  |
| 12 | -135.143 | 4.5 | 1.4645 / 65.8 | element 7 |
| 13 | 98.477 | d13 | air |  |
| 14 | 537.096 | 1.5 | 1.67163 / 38.9 | element 8 |
| 15 | 109.866 | 9.7 | 1.59319 / 67.9 | element 9 |
| 16 | -106.723 | 26 | air |  |
| 17 | infinity | 2 | 1.5168 / 64.1 |  |
| 18 | infinity | 7.8 | air |  |
| 19 | -180.104 | 2.9 | 1.79631 / 41 | element 10 |
| 20 | -975.725 | 1 | air |  |
| 21 | 119.226 | 5.8 | 1.53172 / 49.1 | element 11 |
| 22 | 3284.36 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 400.0 | mm | 1.6 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 113.852 | mm | 0.455 | printed | lens table of Embodiment 6 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.118 |  | 0.00118 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the closest setting: the text says that the second group moves 19.8 toward the
  image, for a magnification of -0.118. The near object distance is not printed. It is calculated
  from the printed magnification.
