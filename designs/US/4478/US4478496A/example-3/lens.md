# Tele zoom with fixed rear part, 103.8 to 194.9 mm, F/4.5, example 3

- lens: US4478496A/example-3
- source: US4478496A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.8 to 194.9
- f_number: 4.5
- half_field_deg: 12 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for photographic cameras, by Canon. The first two groups move for zooming, the third
group with the stop stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d21 |
|---|---|---|---|---|---|---|
| 1 | 103.8 | 4.5 | 12 | 1.11 | 11.5 | 61.185129 |
| 2 | 151.3 | 4.5 | not given | 37.42 | 7.19 | 61.156654 |
| 3 | 194.9 | 4.5 | 6 | 55.16 | 3.23 | 61.15397 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.99 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 60.61 | 1.3 | air |  |
| 3 | 63.52 | 6.5 | 1.61375 / 56.4 | element 2 |
| 4 | -397.46 | d4 | air |  |
| 5 | 197.04 | 1.8 | 1.6968 / 55.5 | element 3 |
| 6 | 42.49 | 4.24 | air |  |
| 7 | -39.35 | 1.8 | 1.713 / 53.8 | element 4 |
| 8 | 43.5 | 4 | 1.84666 / 23.9 | element 5 |
| 9 | 538.7 | d9 | air |  |
| 10 | 93.78 | 6.5 | 1.735 / 49.8 | element 6 |
| 11 | -32.38 | 1.9 | 1.80518 / 25.4 | element 7 |
| 12 | -53.89 | 1.5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 77.08 | 4 | 1.713 / 53.8 | element 8 |
| 15 | -449.05 | 1.5 | air |  |
| 16 | -61.55 | 1.8 | 1.84666 / 23.9 | element 9 |
| 17 | -180.62 | 80.49 | air |  |
| 18 | -29.21 | 2 | 1.56732 / 42.8 | element 10 |
| 19 | -37.91 | 0.15 | air |  |
| 20 | -821.63 | 3.5 | 1.713 / 53.8 | element 11 |
| 21 | -98.29 | d21 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.8 | mm | 0.415 | printed | table |
| f_2 | focal length | position 2 | 151.3 | mm | 0.605 | printed | table |
| f_3 | focal length | position 3 | 194.9 | mm | 0.78 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
