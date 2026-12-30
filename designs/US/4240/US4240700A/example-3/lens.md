# Zoom lens, 11 elements, 36.011 to 83.003 mm

- lens: US4240700A/example-3
- source: US4240700A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.011 to 83.003
- f_number: not given
- half_field_deg: 32.4 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Wide angle zoom lens having a high
variation ratio". It has 11 elements with spherical surfaces only. The focal length is 36.011 to
83.003 mm, with a half field of 32.4 to 14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.011 | not given | 32.4 | 1.09 | 27.284 | 46.721288 |
| 2 | not given | not given | not given | 11.36 | 15.404 | 51.477728 |
| 3 | 83.003 | not given | 14 | 15.283 | 2.365 | 62.583305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12988 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 104.685 | 4.49 | 1.816 / 46.6 | element 2 |
| 3 | -395.931 | 0.16 | air |  |
| 4 | 45.751 | 5.74 | 1.58913 / 61.1 | element 3 |
| 5 | 458.05 | d5 | air |  |
| 6 | 9802.181 | 1.45 | 1.883 / 40.8 | element 4 |
| 7 | 20.159 | 8.43 | air |  |
| 8 | -40.152 | 1.18 | 1.618 / 63.4 | element 5 |
| 9 | 94.619 | 0.1 | air |  |
| 10 | 45.094 | 3.68 | 1.80518 / 25.4 | element 6 |
| 11 | -108.258 | d11 | air |  |
| 12 | -1335.144 | 2.02 | 1.804 / 46.6 | element 7 |
| 13 | -73.057 | 0.28 | air |  |
| 14 | 43.537 | 2.4 | 1.804 / 46.6 | element 8 |
| 15 | 155.661 | 0.1 | air |  |
| 16 | 24.992 | 4.31 | 1.53172 / 48.9 | element 9 |
| 17 | 815.087 | 0.97 | air |  |
| 18 | -137.003 | 10.44 | 1.84666 / 23.9 | element 10 |
| 19 | 21.786 | 2.86 | air |  |
| 20 | 227.782 | 3.76 | 1.48749 / 70.1 | element 11 |
| 21 | -25.281 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.011 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 83.003 | mm | 0.332 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
