# Telephoto lens, 9 elements, 100 mm, f/3.6

- lens: US4709998A/embodiment-3
- source: US4709998A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 6.3
- magnification: -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/3.6, with a half field of 6.3
degrees. The table gives 2 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 3.6 | 6.3 | infinity | 0 | 2.16 | 33.634424 |
| 2 | not given | not given | not given | 1107.74231 | -0.1 | 10.81 | 33.640478 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.086 | 3.92 | 1.48749 / 70.15 | element 1 |
| 2 | 722.344 | 0.17 | air |  |
| 3 | 44.341 | 3.98 | 1.497 / 81.61 | element 2 |
| 4 | -184.266 | 0.91 | air |  |
| 5 | -169.021 | 1.65 | 1.6727 / 32.1 | element 3 |
| 6 | 74.825 | 0.17 | air |  |
| 7 | 26.266 | 2.67 | 1.48749 / 70.15 | element 4 |
| 8 | 56.149 | 10.17 | air |  |
| 9 | 200.934 | 1.73 | 1.80518 / 25.43 | element 5 |
| 10 | -93.087 | 0.97 | 1.6125 / 44.9 | element 6 |
| 11 | 16.424 | 18.28 | air |  |
| 12 | 34.3 | 1.59 | 1.48749 / 70.15 | element 7 |
| 13 | 104.99 | d13 | air |  |
| 14 | -180.05 | 1.65 | 1.63636 / 35.37 | element 8 |
| 15 | -35.61 | 0.91 | air |  |
| 16 | -33.61 | 0.97 | 1.6779 / 50.72 | element 9 |
| 17 | -213.17 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1 |  | 0.05 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the near setting at 1/10. The first three units move together. The near object
  distance is not printed. It is calculated from the printed magnification.
- Stop: the aberration tables have an empty row between surfaces 11 and 12, which is the stop. Its
  distance is not printed.
