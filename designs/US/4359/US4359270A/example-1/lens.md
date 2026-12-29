# Zoom lens, 12 elements, 35.97 to 132 mm, f/4.1

- lens: US4359270A/example-1
- source: US4359270A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 35.97 to 132
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 35.97 to 132 mm at f/4.1. The table gives 5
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 35.97 | 4.1 | not given | 1.47 | 34.35 | 5.8 | 42.258452 |
| 2 | 50 | 4.1 | not given | 14.79 | 26.72 | 3.35 | 46.566713 |
| 3 | 80 | 4.1 | not given | 28.04 | 15.52 | 1.08 | 55.225405 |
| 4 | 100 | 4.1 | not given | 33.34 | 10.41 | 0.39 | 59.892159 |
| 5 | 132 | 4.1 | not given | 45.64 | 4.34 | 1.59 | 56.079683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 67.312 | 8.2 | 1.618 / 63.4 | element 2 |
| 3 | 388 | 0.1 | air |  |
| 4 | 75.596 | 6.22 | 1.67 / 57.3 | element 3 |
| 5 | 325.5 | d5 | air |  |
| 6 | 1370 | 1.11 | 1.741 / 52.7 | element 4 |
| 7 | 20.382 | 6.16 | air |  |
| 8 | -108.316 | 1 | 1.64328 / 47.9 | element 5 |
| 9 | 49.832 | 2.39 | air |  |
| 10 | 35.571 | 3.28 | 1.84666 / 23.9 | element 6 |
| 11 | 126 | d11 | air |  |
| 12 | 104.599 | 2.31 | 1.7725 / 49.6 | element 7 |
| 13 | -225 | d13 | air |  |
| 14 | 20.5 | 8.07 | 1.54072 / 47.2 | element 8 |
| 15 | -45.3 | 1.21 | 1.80518 / 25.4 | element 9 |
| 16 | 60.078 | 11.01 | air |  |
| 17 | 56.85 | 2.1 | 1.84666 / 23.9 | element 10 |
| 18 | 25.92 | 5.63 | 1.66446 / 35.8 | element 11 |
| 19 | -28.75 | 3.37 | air |  |
| 20 | -16.827 | 1.2 | 1.883 / 40.8 | element 12 |
| 21 | -39.006 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.97 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 132 | mm | 0.528 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
