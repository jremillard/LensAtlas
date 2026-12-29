# Zoom lens, 11 elements, 24.7 to 48.5 mm

- lens: US4241981A/example-2
- source: US4241981A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: not given
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide angle zoom lens".
It has 11 elements with spherical surfaces only. The focal length is 24.7 to 48.5 mm, with a half
field of 42.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d22 |
|---|---|---|---|---|---|
| 1 | 24.7 | not given | 42.5 | 20.12 | 38.55262 |
| 2 | 48.5 | not given | not given | 0.89 | 61.310857 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.536 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 41.34 | 3.67 | air |  |
| 3 | 100.246 | 5.52 | 1.60342 / 38 | element 2 |
| 4 | -85.725 | 0 | air |  |
| 5 | -85.725 | 1.5 | 1.816 / 46.6 | element 3 |
| 6 | -92.3 | 0.1 | air |  |
| 7 | 34.227 | 1.4 | 1.83481 / 42.7 | element 4 |
| 8 | 16.9 | 6.44 | air |  |
| 9 | -144.78 | 1.42 | 1.618 / 63.4 | element 5 |
| 10 | 29.61 | 2.74 | air |  |
| 11 | 27.353 | 3.49 | 1.69895 / 30.1 | element 6 |
| 12 | 189 | d12 | air |  |
| 13 | 48.07 | 2.28 | 1.67 / 57.4 | element 7 |
| 14 | -148 | 2.4 | air |  |
| 15 | 27.832 | 1.62 | 1.618 / 63.4 | element 8 |
| 16 | 37.63 | 0.1 | air |  |
| 17 | 19.668 | 8.95 | 1.58144 / 40.7 | element 9 |
| 18 | -24.213 | 0 | air |  |
| 19 | -24.213 | 2.51 | 1.84666 / 23.9 | element 10 |
| 20 | 17.35 | 1.92 | air |  |
| 21 | 2444.907 | 2.17 | 1.72151 / 29.2 | element 11 |
| 22 | -23.37 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of 85 degrees at the wide end for the zoom lens of this
  invention.
