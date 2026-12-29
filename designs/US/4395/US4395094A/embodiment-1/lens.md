# Camera lens, 6 elements, 51.6 mm, f/1.8

- lens: US4395094A/embodiment-1
- source: US4395094A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 51.6
- f_number: 1.8
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: program
- magnification: -0.2

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Large aperture ratio photographic lens with
means for correcting aberrations". It has 6 elements with spherical surfaces only. The focal length
is 51.6 mm at f/1.8, with a half field of 22.71 degrees, at a magnification of -0.2. The table gives
2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | s6 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 1.8 | 22.715 | infinity | 0 | 12.867 | 7.067 | 37.347809 |
| 2 | not given | not given | not given | 286.916 | -0.2 | 17.622 | 11.822 | 47.327978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9 | 4.6 | 1.80411 / 46.4 | element 1 |
| 2 | 353.259 | 0.1 | air |  |
| 3 | 21.215 | 4.7 | 1.713 / 54 | element 2 |
| 4 | 35.262 | 1.4 | air |  |
| 5 | 63.1 | 1.1 | 1.6727 / 32.2 | element 3 |
| 6 | 16.12 | d6 | air |  |
| 7 | -16.588 | 1.3 | 1.74 / 28.3 | element 4 |
| 8 | -100 | 5.4 | 1.76684 / 46.8 | element 5 |
| 9 | -20.429 | 0.1 | air |  |
| 10 | 204.3 | 3.45 | 1.80411 / 46.4 | element 6 |
| 11 | -54.861 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.2 |  | 0.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
