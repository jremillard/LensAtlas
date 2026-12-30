# Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.04

- lens: US4824226A/embodiment-3
- source: US4824226A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.65 to 2.04
- half_field_deg: 24.16 to 4.515
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 13 elements with spherical surfaces only. The focal length is 9.25 to 52.5 mm at
f/1.65 to 2.04, with a half field of 24.16 to 4.515 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.25 | 1.65 | 24.16 | 1 | 19.769 | 5.388 | 8.454899 |
| 2 | 22 | not given | not given | 12.951 | 6.858 | 6.348 | 8.455267 |
| 3 | 52.5 | 2.04 | 4.515 | 20.057 | 4.6 | 1.5 | 8.455275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.11111 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 34.11019 | 4.8 | 1.5168 / 59.48 | element 2 |
| 3 | -60.62752 | 0.1 | air |  |
| 4 | 25.60764 | 3 | 1.713 / 53.93 | element 3 |
| 5 | 74.77106 | d5 | air |  |
| 6 | 111.11111 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 12.39389 | 2.8 | air |  |
| 8 | -14.56022 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 13.55883 | 2.8 | 1.80518 / 25.43 | element 6 |
| 10 | -56.76601 | d10 | air |  |
| 11 | -23.39904 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | -340.72686 | d12 | air |  |
| 13 | 64.86738 | 4 | 1.7725 / 49.77 | element 8 |
| 14 | -23.47176 | 0.2 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 25.91534 | 3.8 | 1.713 / 53.93 | element 9 |
| 17 | -78.84303 | 2.1 | air |  |
| 18 | -17.04538 | 0.8 | 1.80741 / 31.59 | element 10 |
| 19 | -149.8575 | 7.3 | air |  |
| 20 | 66.4617 | 4 | 1.6935 / 50.29 | element 11 |
| 21 | -23.45352 | 0.48 | air |  |
| 22 | 39.58129 | 0.8 | 1.80518 / 25.43 | element 12 |
| 23 | 11.73938 | 3.14 | air |  |
| 24 | 17.08209 | 3.8 | 1.72 / 50.31 | element 13 |
| 25 | -86.94366 | 5.14 | air |  |
| 26 | infinity | 5.5 | 1.5168 / 59.48 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
