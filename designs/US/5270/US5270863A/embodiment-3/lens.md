# Zoom lens, 7 elements, 10 to 20 mm, f/4.5 to 6.4

- lens: US5270863A/embodiment-3
- source: US5270863A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 4.5 to 6.4
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/4.5 to 6.4, with a half field of 23 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.5 | 23 | 10.406 | 5.278 | 7.831 | 1.15973 |
| 2 | not given | not given | not given | 5.318 | 6.947 | 11.25 | 1.159375 |
| 3 | 20 | 6.4 | 12 | 1 | 5.278 | 17.267 | 1.159657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5293 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 7.1938 | 3.1218 | air |  |
| 3 | -23.2691 | 1 | 1.6968 / 55.52 | element 2 |
| 4 | -50.9141 | 0.2 | air |  |
| 5 | 10.6858 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 15.0281 | d6 | air |  |
| 7 | 16.1064 | 1.6 | 1.79952 / 42.24 | element 4 |
| 8 | -22.7496 | 0.2 | air | stop |
| 9 | 7.1814 | 2.0113 | 1.57309 / 42.57 | element 5 |
| 10 | -14.0151 | 3.2493 | 1.80518 / 25.43 | element 6 |
| 11 | 5.1904 | d11 | air |  |
| 12 | 16.4793 | 1.9 | 1.49216 / 57.5 | element 7 |
| 13 | -16.8958 | d13 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d6 = 5.318, d11 = 6.947, d13 = 11.25 mm.
- Stop: the patent marks this surface as the pupil.
