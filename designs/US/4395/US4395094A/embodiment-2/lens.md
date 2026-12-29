# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4395094A/embodiment-2
- source: US4395094A
- example: Embodiment 2, in text.md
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
| 1 | 51.6 | 1.4 | 22.715 | infinity | 0 | 13.623 | 7.223 | 38.221056 |
| 2 | not given | not given | not given | 364.224 | -0.15 | 16.577 | 10.177 | 45.766151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.5 | 4.5 | 1.77279 / 49.4 | element 1 |
| 2 | 4804.893 | 0.15 | air |  |
| 3 | 25.448 | 5 | 1.80411 / 46.4 | element 2 |
| 4 | 43.781 | 1.8 | air |  |
| 5 | 78.162 | 1.8 | 1.64831 / 33.8 | element 3 |
| 6 | 17.822 | d6 | air |  |
| 7 | -17.711 | 1.65 | 1.7552 / 27.6 | element 4 |
| 8 | -200 | 6.15 | 1.78797 / 47.5 | element 5 |
| 9 | -26.332 | 0.15 | air |  |
| 10 | -135.239 | 4.6 | 1.77279 / 49.4 | element 6 |
| 11 | -33.578 | 0.2 | air |  |
| 12 | 124.264 | 2.15 | 1.80411 / 46.4 | element 7 |
| 13 | -82604.571 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.15 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
