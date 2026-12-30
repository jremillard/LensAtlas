# Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.7

- lens: US5270863A/embodiment-6
- source: US5270863A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 4 to 5.7
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/4 to 5.7, with a half field of 23 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4 | 23 | 11.428 | 3.177 | 7.494 | 1.159618 |
| 2 | not given | not given | not given | 6.195 | 5.993 | 9.911 | 1.159537 |
| 3 | 20 | 5.7 | 12 | 1 | 5.757 | 15.372 | 1.159719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.7823 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 7.8134 | 3.1161 | air |  |
| 3 | 9.1395 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 11.788 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 20.2183 | 1.6 | 1.7725 / 49.66 | element 3 |
| 7 | -23.4407 | 0.2 | air |  |
| 8 | 9.0615 | 2.0513 | 1.7725 / 49.66 | element 4 |
| 9 | 59.6821 | 0.5 | air |  |
| 10 | -52.6111 | 3.7641 | 1.80518 / 25.43 | element 5 |
| 11 | 5.7398 | d11 | air |  |
| 12 | 17.5525 | 2.3 | 1.51633 / 64.15 | element 6 |
| 13 | -16.786 | d13 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d4 = 6.195, d11 = 5.993, d13 = 9.911 mm.
- Stop: the patent marks this surface as the pupil.
