# Zoom lens, 11 elements, 35.996 to 82.997 mm

- lens: US4240700A/example-2
- source: US4240700A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.996 to 82.997
- f_number: not given
- half_field_deg: 32.1 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Wide angle zoom lens having a high
variation ratio". It has 11 elements with spherical surfaces only. The focal length is 35.996 to
82.997 mm, with a half field of 32.1 to 13.9 degrees. The table gives 3 positions.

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
| 1 | 35.996 | not given | 32.1 | 0.98 | 27.77 | 46.404352 |
| 2 | not given | not given | not given | 13.236 | 15.077 | 52.331066 |
| 3 | 82.997 | not given | 13.9 | 19.746 | 2.376 | 62.582102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3092.123 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 104.769 | 4.33 | 1.816 / 46.6 | element 2 |
| 3 | -570.048 | 0.16 | air |  |
| 4 | 65.977 | 4.49 | 1.6516 / 58.6 | element 3 |
| 5 | 2158.113 | d5 | air |  |
| 6 | 11866.281 | 1.45 | 1.883 / 40.8 | element 4 |
| 7 | 21.855 | 9.06 | air |  |
| 8 | -45.651 | 1.19 | 1.618 / 63.4 | element 5 |
| 9 | 185.6 | 0.1 | air |  |
| 10 | 48.905 | 3.4 | 1.80518 / 25.4 | element 6 |
| 11 | -168.19 | d11 | air |  |
| 12 | 125.99 | 2.28 | 1.804 / 46.6 | element 7 |
| 13 | -138.952 | 0.28 | air |  |
| 14 | 38.738 | 2.97 | 1.804 / 46.6 | element 8 |
| 15 | 118.93 | 0.1 | air |  |
| 16 | 26.088 | 3.11 | 1.53172 / 48.9 | element 9 |
| 17 | 68.374 | 2.57 | air |  |
| 18 | -281.1 | 9.66 | 1.84666 / 23.9 | element 10 |
| 19 | 21.464 | 1.89 | air |  |
| 20 | 85.12 | 4.7 | 1.48749 / 70.1 | element 11 |
| 21 | -26.537 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.996 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 82.997 | mm | 0.332 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
