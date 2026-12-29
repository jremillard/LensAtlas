# Wide-angle lens, 10 elements, 100 mm, f/2.8

- lens: US4759619A/embodiment-4
- source: US4759619A
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program
- magnification: -0.1

## Description

A wide-angle lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide
angle lens system with a rear focusing unit". It has 10 elements with spherical surfaces only. The
focal length is 100 mm at f/2.8, with a half field of 47 degrees, at a magnification of -0.1. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 6.651 behind surface 12, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 47 | infinity | 0 | 36.098 | 182.388497 |
| 2 | not given | not given | not given | 988.993192 | -0.1 | 24.361 | 194.064873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 392.924 | 18.59 | 1.618 / 63.45 | element 1 |
| 2 | 982.308 | 0.585 | air |  |
| 3 | 119.36 | 8.22 | 1.6968 / 56.47 | element 2 |
| 4 | 66.364 | d4 | air |  |
| 5 | 160.037 | 6.029 | 1.6968 / 56.47 | element 3 |
| 6 | 58.671 | 24.39 | air |  |
| 7 | 360.852 | 28.327 | 1.70055 / 27.58 | element 4 |
| 8 | -414.858 | 5.478 | air |  |
| 9 | 146.388 | 4.878 | 1.7725 / 49.77 | element 5 |
| 10 | 60.568 | 10.21 | air |  |
| 11 | 84.759 | 35.429 | 1.62012 / 49.65 | element 6 |
| 12 | -145.13 | 13.302 | air |  |
| 13 | 300.042 | 8.098 | 1.80518 / 25.43 | element 7 |
| 14 | 111.728 | 10.732 | air |  |
| 15 | -135.383 | 13.659 | 1.6 / 64.38 | element 8 |
| 16 | -65.542 | 0.585 | air |  |
| 17 | 678.366 | 5.024 | 1.80518 / 25.43 | element 9 |
| 18 | 168.536 | 19.512 | 1.6 / 64.38 | element 10 |
| 19 | -191.708 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.1 |  | 0.05 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of -0.1. Its object distance is not printed; it is
  calculated from the magnification.
- Stop: the text says that the biconvex lens, whose last surface is 12, is directly in front of the
  aperture stop. The middle of the space is taken.
