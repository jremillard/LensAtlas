# Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.06

- lens: US4824226A/embodiment-2
- source: US4824226A
- example: Embodiment 2, in text.md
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
| 1 | 9.25 | 1.65 | 24.16 | 1 | 19.367 | 5.633 | 10.156652 |
| 2 | 22 | not given | not given | 12.85 | 6.602 | 6.548 | 10.156965 |
| 3 | 52.5 | 2.06 | 4.515 | 19.9 | 4.6 | 1.5 | 10.156777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.11111 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 34.53352 | 4.8 | 1.5168 / 59.48 | element 2 |
| 3 | -62.0217 | 0.1 | air |  |
| 4 | 25.72312 | 3 | 1.713 / 53.93 | element 3 |
| 5 | 76.70563 | d5 | air |  |
| 6 | 68.66689 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 12.37432 | 2.8 | air |  |
| 8 | -14.86682 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 13.78948 | 2.8 | 1.80518 / 25.43 | element 6 |
| 10 | -80.30449 | d10 | air |  |
| 11 | -26.20006 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | 641.10514 | d12 | air |  |
| 13 | 50.44187 | 4 | 1.7725 / 49.77 | element 8 |
| 14 | -26.74399 | 0.2 | air |  |
| 15 | infinity | 5 | 1.5168 / 59.48 |  |
| 16 | infinity | 1.5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 24.83499 | 3.8 | 1.713 / 53.93 | element 9 |
| 19 | -139.88225 | 2.1 | air |  |
| 20 | -16.38216 | 0.8 | 1.80741 / 31.59 | element 10 |
| 21 | -244.38585 | 8.09 | air |  |
| 22 | 66.99445 | 4 | 1.6935 / 50.29 | element 11 |
| 23 | -23.22788 | 0.48 | air |  |
| 24 | 37.33765 | 0.8 | 1.80518 / 25.43 | element 12 |
| 25 | 12.00056 | 3.14 | air |  |
| 26 | 16.69376 | 3.8 | 1.72 / 50.31 | element 13 |
| 27 | -69.45368 | 5.14 | air |  |
| 28 | infinity | 5.5 | 1.5168 / 59.48 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
