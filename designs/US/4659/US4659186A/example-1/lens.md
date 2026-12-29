# Zoom lens, 6 elements, 40 to 60 mm, f/4.5 to 5.6

- lens: US4659186A/example-1
- source: US4659186A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 4.5 to 5.6
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small size zoom lens". It has 6 elements with
spherical surfaces only. The focal length is 40 to 60 mm at f/4.5 to 5.6, with a half field of 28.4
to 19.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 40 | 4.5 | 28.4 | 24.24 | 2.838905 |
| 2 | 50 | not given | not given | 18.24 | 16.171104 |
| 3 | 60 | 5.6 | 19.85 | 14.24 | 29.506563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.53 | 1.48 | 1.755 / 52.3 | element 1 |
| 2 | 231.72 | 1.2 | air |  |
| 3 | -18.35 | 4.98 | 1.7495 / 35.3 | element 2 |
| 4 | 51.56 | 0.79 | air |  |
| 5 | -1885.34 | 1.74 | 1.6968 / 55.5 | element 3 |
| 6 | -28.31 | 0.15 | air |  |
| 7 | 362.79 | 3.62 | 1.6968 / 55.5 | element 4 |
| 8 | -21.28 | d8 | air |  |
| 9 | -19.98 | 1 | 1.7725 / 49.6 | element 5 |
| 10 | -451.43 | 2.61 | air |  |
| 11 | -97.15 | 5.34 | 1.64328 / 47.9 | element 6 |
| 12 | -42.06 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
