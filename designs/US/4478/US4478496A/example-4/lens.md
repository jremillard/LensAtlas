# Tele zoom with fixed rear part, 103.8 to 195 mm, F/4.5, example 4

- lens: US4478496A/example-4
- source: US4478496A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.8 to 195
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 103.8 | 4.5 | 12 | 2.63 | 16.47 | 49.234995 |
| 2 | 155.8 | 4.5 | not given | 32.34 | 8.76 | 49.242119 |
| 3 | 195 | 4.5 | 6 | 44.26 | 2.95 | 49.241093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.74 | 5 | 1.51633 / 64.1 | element 1 |
| 2 | -261.21 | 0.15 | air |  |
| 3 | 140.46 | 7 | 1.618 / 63.4 | element 2 |
| 4 | -190.37 | 1.9 | 1.80518 / 25.4 | element 3 |
| 5 | 2090.85 | d5 | air |  |
| 6 | -489.97 | 3.7 | 1.84666 / 23.9 | element 4 |
| 7 | -37.52 | 1.6 | 1.697 / 48.5 | element 5 |
| 8 | 58.04 | 3.49 | air |  |
| 9 | -38.44 | 1.6 | 1.57957 / 53.7 | element 6 |
| 10 | 368.63 | d10 | air |  |
| 11 | 146.61 | 4.7 | 1.62299 / 58.2 | element 7 |
| 12 | -70.42 | 0.15 | air |  |
| 13 | 57.97 | 6.7 | 1.58313 / 59.4 | element 8 |
| 14 | -46.89 | 1.8 | 1.84666 / 23.9 | element 9 |
| 15 | -255.53 | 11.5 | air |  |
| 16 | infinity | 47.28 | air | stop |
| 17 | 123.33 | 3.8 | 1.56732 / 42.8 | element 10 |
| 18 | -86.31 | 9.5 | air |  |
| 19 | -37.19 | 2.5 | 1.60311 / 60.7 | element 11 |
| 20 | -214.3 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.8 | mm | 0.415 | printed | table |
| f_2 | focal length | position 2 | 155.8 | mm | 0.623 | printed | table |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
