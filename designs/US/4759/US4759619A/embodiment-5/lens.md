# Wide-angle lens, 10 elements, 100 mm, f/2.8

- lens: US4759619A/embodiment-5
- source: US4759619A
- example: Embodiment 5, in text.md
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
- Stop: 7.8805 behind surface 12, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 47 | infinity | 0 | 46.745 | 179.14908 |
| 2 | not given | not given | not given | 975.537959 | -0.1 | 35.047 | 190.847311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.335 | 24.397 | 1.5168 / 64.2 | element 1 |
| 2 | 1229.755 | 0.586 | air |  |
| 3 | 124.948 | 9.759 | 1.618 / 63.45 | element 2 |
| 4 | 65.468 | d4 | air |  |
| 5 | 152.654 | 6.343 | 1.6968 / 56.47 | element 3 |
| 6 | 59.188 | 19.518 | air |  |
| 7 | infinity | 19.518 | 1.683 / 31.52 | element 4 |
| 8 | -574.053 | 1.61 | air |  |
| 9 | 215.886 | 5.855 | 1.7856 / 42.81 | element 5 |
| 10 | 71.298 | 8.149 | air |  |
| 11 | 105.621 | 48.794 | 1.834 / 37.05 | element 6 |
| 12 | -139.318 | 15.761 | air |  |
| 13 | -710.544 | 19.518 | 1.84666 / 23.83 | element 7 |
| 14 | 199.316 | 8.783 | air |  |
| 15 | -630.648 | 13.175 | 1.618 / 63.45 | element 8 |
| 16 | -86.273 | 0.586 | air |  |
| 17 | 544.965 | 7.319 | 1.834 / 37.05 | element 9 |
| 18 | 100.297 | 30.741 | 1.51728 / 69.68 | element 10 |
| 19 | -126.602 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.1 |  | 0.05 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of -0.1. Its object distance is not printed; it is
  calculated from the magnification.
- Stop: the text says that the biconvex lens, whose last surface is 12, is directly in front of the
  aperture stop. The middle of the space is taken.
