# Zoom lens, 18 elements, 185 to 390 mm, f/5.6

- lens: US4345821A/example-2
- source: US4345821A
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 185 to 390
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 185 to 390 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d20 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 185 | 5.6 | not given | 2.33 | 67.7 | 10.61 | 47.987266 |
| 2 | 280 | 5.6 | not given | 36.01 | 31.02 | 13.61 | 47.890362 |
| 3 | 390 | 5.6 | not given | 73.04 | 1.53 | 6.07 | 47.9042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260 | 7 | 1.48749 / 70.1 | element 1 |
| 2 | -260 | 0.1 | air |  |
| 3 | 131 | 8.8 | 1.497 / 81.3 | element 2 |
| 4 | -294.907 | 1.09 | air |  |
| 5 | -289.338 | 3.55 | 1.7725 / 49.6 | element 3 |
| 6 | 112.942 | 6.99 | 1.48749 / 70.1 | element 4 |
| 7 | infinity | d7 | air |  |
| 8 | -550 | 2.65 | 1.618 / 63.4 | element 5 |
| 9 | 137.272 | 5.31 | air |  |
| 10 | -92.741 | 3.94 | 1.80518 / 25.4 | element 6 |
| 11 | -51 | 2.45 | 1.618 / 63.4 | element 7 |
| 12 | 762 | d12 | air |  |
| 13 | 900 | 4.94 | 1.618 / 63.4 | element 8 |
| 14 | -100.422 | 0.1 | air |  |
| 15 | 93.72 | 8.25 | 1.6223 / 53.2 | element 9 |
| 16 | -71 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | -263.618 | 0.1 | air |  |
| 18 | 50.501 | 4.74 | 1.618 / 63.4 | element 11 |
| 19 | 118 | 2.47 | 1.6668 / 33 | element 12 |
| 20 | 47.175 | d20 | air |  |
| 21 | -150 | 2 | 1.7725 / 49.6 | element 13 |
| 22 | 93 | 0.1 | air |  |
| 23 | 44.1 | 4.7 | 1.63636 / 35.4 | element 14 |
| 24 | 166.607 | 40.34 | air |  |
| 25 | 696.315 | 2.4 | 1.83481 / 42.7 | element 15 |
| 26 | 32.889 | 0.95 | air |  |
| 27 | 37.3 | 2.75 | 1.64769 / 33.8 | element 16 |
| 28 | -792 | 40.94 | air |  |
| 29 | -35.75 | 2.88 | 1.83481 / 42.7 | element 17 |
| 30 | -94.5 | 0.87 | air |  |
| 31 | 118.5 | 3.75 | 1.62588 / 35.7 | element 18 |
| 32 | -118.5 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185 | mm | 0.74 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 280 | mm | 1.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
