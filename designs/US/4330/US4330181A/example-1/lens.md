# Zoom lens, 13 elements, 52.03 to 194 mm, f/3.4 to 6.1

- lens: US4330181A/example-1
- source: US4330181A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 52.03 to 194
- f_number: 3.4 to 6.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 13
elements with spherical surfaces only. The focal length is 52.03 to 194 mm at f/3.4 to 6.1. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d24 |
|---|---|---|---|---|---|---|
| 1 | 52.03 | 3.4 | not given | 9.76 | 35.61 | 37.122738 |
| 2 | 80 | not given | not given | 22.67 | 22.7 | 48.925236 |
| 3 | 135 | not given | not given | 35.47 | 9.9 | 69.153233 |
| 4 | 194 | 6.1 | not given | 42.95 | 2.42 | 88.25179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 365.98 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 63.15 | 3.2 | air |  |
| 3 | 62.65 | 8.04 | 1.497 / 81.3 | element 2 |
| 4 | -126.23 | 0.1 | air |  |
| 5 | 132.321 | 4.11 | 1.48749 / 70.2 | element 3 |
| 6 | -272.005 | d6 | air |  |
| 7 | -210.308 | 1.4 | 1.7725 / 49.6 | element 4 |
| 8 | 118.902 | 3.1 | air |  |
| 9 | -44.722 | 1.4 | 1.755 / 52.3 | element 5 |
| 10 | 37.35 | 3.8 | 1.84666 / 23.9 | element 6 |
| 11 | 784 | d11 | air |  |
| 12 | 125.252 | 1.4 | 1.6398 / 34.5 | element 7 |
| 13 | 30.75 | 5.51 | 1.497 / 81.3 | element 8 |
| 14 | -87.527 | 0.1 | air |  |
| 15 | 29.21 | 5.21 | 1.618 / 63.4 | element 9 |
| 16 | 142.289 | 0.2 | air |  |
| 17 | 58.125 | 2.57 | 1.618 / 63.4 | element 10 |
| 18 | 102.077 | 2.6 | air |  |
| 19 | -160 | 1.5 | 1.84666 / 23.9 | element 11 |
| 20 | -700 | 24.13 | air |  |
| 21 | 111.4 | 3.29 | 1.834 / 37.2 | element 12 |
| 22 | -66.3 | 2.64 | air |  |
| 23 | -23.37 | 1.5 | 1.883 / 40.8 | element 13 |
| 24 | -111.4 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.03 | mm | 0.208 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
