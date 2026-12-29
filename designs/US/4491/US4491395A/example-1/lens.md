# Zoom lens, 17 elements, 12.377 to 81.5 mm, f/1.6

- lens: US4491395A/example-1
- source: US4491395A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.377 to 81.5
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 17
elements with spherical surfaces only. The focal length is 12.377 to 81.5 mm at f/1.6. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d14 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 12.377 | 1.6 | not given | 1.628 | 34.51 | 1.483 | 6.553292 |
| 2 | 40 | 1.6 | not given | 24.851 | 7.869 | 4.901 | 6.559647 |
| 3 | 81.5 | 1.6 | not given | 32.964 | 3.431 | 1.225 | 6.510991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 54 | 9.14 | 1.6516 / 58.7 | element 2 |
| 3 | -392.892 | 0.1 | air |  |
| 4 | 83.29 | 4.5 | 1.72916 / 54.7 | element 3 |
| 5 | 396.508 | 0.1 | air |  |
| 6 | 60 | 5.33 | 1.834 / 37.2 | element 4 |
| 7 | 250.634 | d7 | air |  |
| 8 | 191.595 | 1.3 | 1.734 / 51.5 | element 5 |
| 9 | 18.33 | 6.18 | air |  |
| 10 | -29.92 | 1.17 | 1.72916 / 54.7 | element 6 |
| 11 | 17.416 | 4.76 | 1.80518 / 25.4 | element 7 |
| 12 | 138 | d12 | air |  |
| 13 | -25.647 | 1.2 | 1.618 / 63.4 | element 8 |
| 14 | -792 | d14 | air |  |
| 15 | -234 | 3.78 | 1.48749 / 70.1 | element 9 |
| 16 | -25.702 | 0.1 | air |  |
| 17 | 55.71 | 4.02 | 1.618 / 63.4 | element 10 |
| 18 | -62.439 | 1 | air |  |
| 19 | infinity | 8 | 1.55963 / 61.2 | element 11 |
| 20 | 109.125 | 4.5 | air |  |
| 21 | 42.36 | 3.16 | 1.7725 / 49.7 | element 12 |
| 22 | 2824.529 | 0.1 | air |  |
| 23 | 17.279 | 4.87 | 1.64 / 60.1 | element 13 |
| 24 | 147.16 | 2.06 | air |  |
| 25 | -189 | 1.2 | 1.84666 / 23.9 | element 14 |
| 26 | 21.5 | 10.4 | air |  |
| 27 | 48 | 1.2 | 1.80518 / 25.4 | element 15 |
| 28 | 13.703 | 4.13 | air |  |
| 29 | 21823.107 | 2.61 | 1.51633 / 64.1 | element 16 |
| 30 | -33 | 0.1 | air |  |
| 31 | 21.776 | 4.41 | 1.60342 / 38 | element 17 |
| 32 | -37.468 | 3.5 | air |  |
| 33 | infinity | 5.5 | 1.51633 / 64.1 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.377 | mm | 0.0495 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 81.5 | mm | 0.326 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The shortest focal length is printed as 12.377 in the table of the spaces and as 12.395 in the
  heading.
