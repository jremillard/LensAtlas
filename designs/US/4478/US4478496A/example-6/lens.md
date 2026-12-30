# Tele zoom with fixed rear part, 103.8 to 194.63 mm, F/4.5, example 6

- lens: US4478496A/example-6
- source: US4478496A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.8 to 194.63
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 103.8 | 4.5 | 12 | 1.5 | 11.64 | 58.582583 |
| 2 | 153.32 | 4.5 | not given | 25.72 | 5.91 | 58.614252 |
| 3 | 194.63 | 4.5 | 6 | 36.5 | 1.13 | 58.628801 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.23 | 2.1 | 1.80518 / 25.4 | element 1 |
| 2 | 60.41 | 7 | 1.60738 / 56.8 | element 2 |
| 3 | -624.84 | 0.15 | air |  |
| 4 | 130.14 | 3.5 | 1.51633 / 64.1 | element 3 |
| 5 | 1632.82 | d5 | air |  |
| 6 | -1080.17 | 1.8 | 1.6968 / 55.5 | element 4 |
| 7 | 43.47 | 4.22 | air |  |
| 8 | -39.75 | 1.8 | 1.72916 / 54.7 | element 5 |
| 9 | 42.29 | 4 | 1.84666 / 23.9 | element 6 |
| 10 | 11821.1 | d10 | air |  |
| 11 | 402.41 | 6.5 | 1.62012 / 49.6 | element 7 |
| 12 | -29.99 | 1.7 | 1.80518 / 25.4 | element 8 |
| 13 | -47.62 | 0.15 | air |  |
| 14 | 54.33 | 6.7 | 1.60562 / 43.7 | element 9 |
| 15 | -48.68 | 1.8 | 1.84666 / 23.9 | element 10 |
| 16 | -258.34 | 9.99 | air |  |
| 17 | infinity | 44.93 | air | stop |
| 18 | 112.28 | 3.8 | 1.56883 / 56.3 | element 11 |
| 19 | -116.32 | 15.42 | air |  |
| 20 | -37.29 | 2.5 | 1.61272 / 58.7 | element 12 |
| 21 | -170.79 | d21 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.8 | mm | 0.415 | printed | table |
| f_2 | focal length | position 2 | 153.32 | mm | 0.613 | printed | table |
| f_3 | focal length | position 3 | 194.63 | mm | 0.779 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
