# Zoom lens, 10 elements, 77.85 to 192.21 mm, f/5.6

- lens: US4639095A/example-1
- source: US4639095A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.85 to 192.21
- f_number: 5.6
- half_field_deg: 17.25 to 7.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 77.85 to 192.21 mm at f/5.6, with a half field of 17.25
to 7.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 77.85 | 5.6 | 17.25 | 1.224 | 16.5 | 50.181205 |
| 2 | 146.25 | 5.6 | not given | 60.247 | 7.477 | 50.164949 |
| 3 | 192.21 | 5.6 | 7.15 | 76.309 | 1.415 | 50.146869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.88 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 64.39 | 0.5 | air |  |
| 3 | 66.42 | 8.64 | 1.65844 / 50.9 | element 2 |
| 4 | -425.98 | d4 | air |  |
| 5 | 391.44 | 1.45 | 1.63854 / 55.4 | element 3 |
| 6 | 64.59 | 1.32 | air |  |
| 7 | -52.41 | 1.45 | 1.6935 / 53.2 | element 4 |
| 8 | 28.01 | 2.64 | 1.84666 / 23.9 | element 5 |
| 9 | 75.38 | d9 | air |  |
| 10 | 198.86 | 2 | 1.6935 / 53.2 | element 6 |
| 11 | -132.94 | 0.15 | air |  |
| 12 | 43.64 | 6 | 1.66672 / 48.3 | element 7 |
| 13 | -32.6 | 1.5 | 1.84666 / 23.9 | element 8 |
| 14 | -217.27 | 1 | air |  |
| 15 | infinity | 27.15 | air | stop |
| 16 | 109.56 | 2.79 | 1.58904 / 53.2 | element 9 |
| 17 | -114.36 | 17.35 | air |  |
| 18 | -24.67 | 3.39 | 1.62299 / 58.2 | element 10 |
| 19 | -44.22 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.85 | mm | 0.311 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 146.25 | mm | 0.585 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 192.21 | mm | 0.769 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
