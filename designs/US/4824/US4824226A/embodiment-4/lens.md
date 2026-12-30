# Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.06

- lens: US4824226A/embodiment-4
- source: US4824226A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.65 to 2.06
- half_field_deg: 24.16 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 13 elements with spherical surfaces only. The focal length is 9.25 to 52.5 mm at
f/1.65 to 2.06, with a half field of 24.16 to 4.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 9.25 | 1.65 | 24.16 | 1 | 20.145 | 5.589 | 11.345088 |
| 2 | 22 | not given | not given | 12.902 | 7.58 | 6.253 | 11.34415 |
| 3 | 52.5 | 2.06 | 4.515 | 19.934 | 5.3 | 1.5 | 11.345357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.11111 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 34.66868 | 5 | 1.5168 / 59.48 | element 2 |
| 3 | -62.61592 | 0.1 | air |  |
| 4 | 25.72661 | 3 | 1.713 / 53.93 | element 3 |
| 5 | 77.14987 | d5 | air |  |
| 6 | 86.74878 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 12.45883 | 2.8 | air |  |
| 8 | -15.11492 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 13.72752 | 2.8 | 1.80518 / 25.43 | element 6 |
| 10 | -64.75453 | d10 | air |  |
| 11 | -24.87919 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | 497.66673 | d12 | air |  |
| 13 | 73.27145 | 4 | 1.7725 / 49.77 | element 8 |
| 14 | -26.03654 | 0.2 | air |  |
| 15 | infinity | 3 | 1.5168 / 59.48 |  |
| 16 | infinity | 1.5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 26.66839 | 3.8 | 1.713 / 53.93 | element 9 |
| 19 | -85.0453 | 2.1 | air |  |
| 20 | -18.406 | 0.8 | 1.80741 / 31.59 | element 10 |
| 21 | -211.78858 | 9 | air |  |
| 22 | 69.30559 | 4 | 1.6935 / 50.29 | element 11 |
| 23 | -25.44289 | 0.48 | air |  |
| 24 | 37.7226 | 0.8 | 1.80518 / 25.43 | element 12 |
| 25 | 12.39299 | 3.14 | air |  |
| 26 | 16.87361 | 3.8 | 1.72 / 50.31 | element 13 |
| 27 | -97.49989 | 5.14 | air |  |
| 28 | infinity | 5.5 | 1.5168 / 59.48 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
