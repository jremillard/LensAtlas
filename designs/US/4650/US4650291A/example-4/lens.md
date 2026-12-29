# Zoom lens, 16 elements, 81.57 to 195.96 mm, f/4

- lens: US4650291A/example-4
- source: US4650291A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.57 to 195.96
- f_number: 4
- half_field_deg: 14.85 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 81.57 to 195.96 mm at f/4, with a half field of 14.85 to 6.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 81.57 | 4 | 14.85 | 3.04 | 37.29 | 8.98 | 45.643737 |
| 2 | 127.09 | 4 | not given | 25.34 | 22.95 | 3.72 | 45.643652 |
| 3 | 195.96 | 4 | 6.3 | 39.38 | 1.26 | 13.06 | 45.644352 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.45 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 91.71 | 7.1 | 1.58913 / 61 | element 2 |
| 3 | -171.64 | 0.12 | air |  |
| 4 | 76.21 | 4 | 1.58913 / 61 | element 3 |
| 5 | 189.71 | d5 | air |  |
| 6 | -297.1 | 1.65 | 1.713 / 53.8 | element 4 |
| 7 | 60.5 | 3.42 | air |  |
| 8 | -73.78 | 1.65 | 1.713 / 53.8 | element 5 |
| 9 | 38.47 | 4.1 | 1.80518 / 25.4 | element 6 |
| 10 | 281.86 | d10 | air |  |
| 11 | 101.41 | 1.7 | 1.64769 / 33.8 | element 7 |
| 12 | 34.35 | 6.2 | 1.58913 / 61 | element 8 |
| 13 | -131 | d13 | air |  |
| 14 | infinity | 1.83 | air | stop |
| 15 | 45.99 | 6 | 1.51823 / 59 | element 9 |
| 16 | -75.87 | 1 | 1.72342 / 38 | element 10 |
| 17 | 148.29 | 0.15 | air |  |
| 18 | 42.34 | 3.8 | 1.51835 / 60.3 | element 11 |
| 19 | 364.18 | 8.6 | air |  |
| 20 | 19.23 | 2 | 1.68893 / 31.1 | element 12 |
| 21 | 16.4 | 19.5 | air |  |
| 22 | 107.65 | 1.8 | 1.84666 / 23.9 | element 13 |
| 23 | -419.91 | 1.8 | 1.7725 / 49.6 | element 14 |
| 24 | 33.49 | 17.5 | air |  |
| 25 | 48.88 | 3.9 | 1.618 / 63.4 | element 15 |
| 26 | -1183.49 | 1.1 | 1.7552 / 27.5 | element 16 |
| 27 | 170.07 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.57 | mm | 0.326 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 127.09 | mm | 0.508 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 195.96 | mm | 0.784 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range of 2ω in the wrong order, the small angle first.
