# Wide-angle lens, 8 elements, 100 mm, f/2.8

- lens: US4759619A/embodiment-1
- source: US4759619A
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program
- magnification: -0.1

## Description

A wide-angle lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide
angle lens system with a rear focusing unit". It has 8 elements with spherical surfaces only. The
focal length is 100 mm at f/2.8, with a half field of 42 degrees, at a magnification of -0.1. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 7.2065 behind surface 8, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 42 | infinity | 0 | 38.618 | 151.303247 |
| 2 | not given | not given | not given | 997.867481 | -0.1 | 27.573 | 162.275133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 452.582 | 11.928 | 1.7106 / 43.25 | element 1 |
| 2 | 1563.231 | 0.487 | air |  |
| 3 | 117.218 | 4.472 | 1.51112 / 60.5 | element 2 |
| 4 | 62.786 | d4 | air |  |
| 5 | 167.395 | 4.743 | 1.5168 / 64.2 | element 3 |
| 6 | 48.647 | 32.52 | air |  |
| 7 | 135.029 | 39.838 | 1.77551 / 37.9 | element 4 |
| 8 | -356.346 | 14.413 | air |  |
| 9 | 687.824 | 15.65 | 1.741 / 52.67 | element 5 |
| 10 | -153.659 | 10.586 | 1.80518 / 25.4 | element 6 |
| 11 | 148.539 | 6.504 | air |  |
| 12 | -137.606 | 8.13 | 1.62135 / 61.28 | element 7 |
| 13 | -74.121 | 0.487 | air |  |
| 14 | 875.879 | 11.382 | 1.6583 / 58.52 | element 8 |
| 15 | -115.002 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.1 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the setting for a magnification of -0.1. Its object distance is not printed; it is
  calculated from the magnification.
- Stop: the text says that the biconvex lens, whose last surface is 8, is directly in front of the
  aperture stop. The middle of the space is taken.
