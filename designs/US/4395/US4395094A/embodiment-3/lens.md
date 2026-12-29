# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4395094A/embodiment-3
- source: US4395094A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 51.6
- f_number: 1.4
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: program
- magnification: -0.15

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Large aperture ratio photographic lens with
means for correcting aberrations". It has 7 elements with spherical surfaces only. The focal length
is 51.6 mm at f/1.4, with a half field of 22.71 degrees, at a magnification of -0.15. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | s6 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 1.4 | 22.715 | infinity | 0 | 16.121 | 8.421 | 37.964068 |
| 2 | not given | not given | not given | 354.649 | -0.15 | 17.894 | 10.194 | 45.649426 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.529 | 4.8 | 1.744 / 45.1 | element 1 |
| 2 | 490.732 | 0.1 | air |  |
| 3 | 27.052 | 5.9 | 1.79631 / 41 | element 2 |
| 4 | 46.072 | 1.3 | air |  |
| 5 | 87.913 | 1.6 | 1.69895 / 30.1 | element 3 |
| 6 | 17.602 | d6 | air |  |
| 7 | -17.356 | 1 | 1.72825 / 28.3 | element 4 |
| 8 | -500 | 7 | 1.80411 / 46.4 | element 5 |
| 9 | -26.968 | 0.2 | air |  |
| 10 | -94.634 | 4.4 | 1.713 / 54 | element 6 |
| 11 | -31.468 | 0.1 | air |  |
| 12 | 114.654 | 2.5 | 1.76684 / 46.8 | element 7 |
| 13 | -260.047 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.15 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
