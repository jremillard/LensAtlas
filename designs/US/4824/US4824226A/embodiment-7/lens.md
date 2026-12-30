# Zoom lens, 14 elements, 9.25 to 52.5 mm, f/1.68 to 2.08

- lens: US4824226A/embodiment-7
- source: US4824226A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.68 to 2.08
- half_field_deg: 24.16 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 14 elements with spherical surfaces only. The focal length is 9.25 to 52.5 mm at
f/1.68 to 2.08, with a half field of 24.16 to 4.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 9.25 | 1.68 | 24.16 | 0.999 | 24.262 | 1.656 | 7.066894 |
| 2 | 22 | not given | not given | 13.551 | 10.056 | 3.31 | 7.067141 |
| 3 | 52.5 | 2.08 | 4.515 | 21.217 | 4.2 | 1.5 | 7.0668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.10718 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 36.41112 | 5.5 | 1.5168 / 59.48 | element 2 |
| 3 | -64.90645 | 0.1 | air |  |
| 4 | 26.50369 | 3.3 | 1.713 / 53.93 | element 3 |
| 5 | 71.87697 | d5 | air |  |
| 6 | 237.23442 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 12.66557 | 2.6 | air |  |
| 8 | -15.60426 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 15.60426 | 2.8 | 1.80518 / 25.43 | element 6 |
| 10 | -156.08413 | d10 | air |  |
| 11 | -19.26521 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | -171.73288 | d12 | air |  |
| 13 | -643.67461 | 3.3 | 1.67 / 57.07 | element 8 |
| 14 | -20.88796 | 0.1 | air |  |
| 15 | 45.26626 | 3 | 1.691 / 54.75 | element 9 |
| 16 | -45.26626 | 0.2 | air |  |
| 17 | infinity | 5 | 1.5168 / 64.12 |  |
| 18 | infinity | 1.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 24.41512 | 2.8 | 1.713 / 53.93 | element 10 |
| 21 | 82.56527 | 2.1 | air |  |
| 22 | -20.78909 | 0.8 | 1.80518 / 25.43 | element 11 |
| 23 | -86.41033 | 8 | air |  |
| 24 | infinity | 3 | 1.691 / 54.75 | element 12 |
| 25 | -24.72725 | 0.3 | air |  |
| 26 | 23.41492 | 0.95 | 1.80518 / 25.43 | element 13 |
| 27 | 12.22804 | 3.2 | air |  |
| 28 | 19.35767 | 3.3 | 1.691 / 54.75 | element 14 |
| 29 | -125.57673 | 5.14 | air |  |
| 30 | infinity | 5.3 | 1.5168 / 64.12 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
