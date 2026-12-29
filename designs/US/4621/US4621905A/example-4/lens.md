# Zoom lens, 14 elements, 1 to 5.7 mm, f/1.25 to 1.45

- lens: US4621905A/example-4
- source: US4621905A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.25 to 1.45
- half_field_deg: 25.15 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Fast compact zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.7 mm at f/1.25 to 1.45, with a half field
of 25.15 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 25.15 | 0.1736 | 2.4778 | 0.3333 | 0.760076 |
| 2 | 2.8 | not given | not given | 1.847 | 0.5955 | 0.5423 | 0.759002 |
| 3 | 5.7 | 1.45 | 4.7 | 2.5424 | 0.295 | 0.1474 | 0.75633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.245 | 0.22 | 1.80518 / 25.4 | element 1 |
| 2 | 4.488 | 0.88 | 1.60311 / 60.7 | element 2 |
| 3 | -11.11 | 0.02 | air |  |
| 4 | 3.482 | 0.49 | 1.6968 / 55.5 | element 3 |
| 5 | 10.5 | d5 | air |  |
| 6 | 9.849 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.532 | 0.42 | air |  |
| 8 | -1.924 | 0.11 | 1.735 / 49.8 | element 5 |
| 9 | 1.925 | 0.35 | 1.84666 / 23.9 | element 6 |
| 10 | -34.795 | d10 | air |  |
| 11 | -2.392 | 0.11 | 1.6968 / 55.5 | element 7 |
| 12 | -30.443 | d12 | air |  |
| 13 | 9.794 | 0.48 | 1.713 / 53.8 | element 8 |
| 14 | -2.514 | 0.34 | air |  |
| 15 | infinity | 0.22 | air | stop |
| 16 | 5.844 | 0.33 | 1.6968 / 55.5 | element 9 |
| 17 | -8.457 | 0.24 | air |  |
| 18 | -2.141 | 0.13 | 1.84666 / 23.9 | element 10 |
| 19 | -4.49 | 0.02 | air |  |
| 20 | 2.059 | 0.43 | 1.6968 / 55.5 | element 11 |
| 21 | 10.866 | 0.94 | air |  |
| 22 | 2.706 | 0.11 | 1.84666 / 23.9 | element 12 |
| 23 | 1.167 | 0.33 | air |  |
| 24 | -5.443 | 0.28 | 1.51633 / 64.1 | element 13 |
| 25 | -2.351 | 0.02 | air |  |
| 26 | 1.48 | 0.47 | 1.62299 / 58.2 | element 14 |
| 27 | -22.532 | 0.22 | air |  |
| 28 | infinity | 0.58 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
