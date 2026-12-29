# Zoom lens, 14 elements, 100 to 238.6 mm, f/4

- lens: US4509833A/example-8
- source: US4509833A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 238.6
- f_number: 4
- half_field_deg: 36.75 to 17.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 14 elements with spherical surfaces only. The focal length is 100 to 238.6 mm at f/4,
with a half field of 36.75 to 17.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.75 | 149.2 | 3.63 | 112.963684 |
| 2 | 195.6 | 4 | not given | 24.94 | 15.49 | 160.423361 |
| 3 | 238.6 | 4 | 17.35 | 1.47 | 20.73 | 181.397161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 676.24 | 23.38 | 1.60311 / 60.7 | element 1 |
| 2 | -3248.28 | 0.45 | air |  |
| 3 | 357.98 | 6.9 | 1.804 / 46.6 | element 2 |
| 4 | 83.46 | 30.61 | air |  |
| 5 | 998.39 | 15.33 | 1.63636 / 35.4 | element 3 |
| 6 | -257.53 | 2.94 | air |  |
| 7 | -223.5 | 5.88 | 1.816 / 46.6 | element 4 |
| 8 | 760.69 | 0.49 | air |  |
| 9 | 125.71 | 10.64 | 1.80518 / 25.4 | element 5 |
| 10 | 200.06 | d10 | air |  |
| 11 | 141.8 | 7.7 | 1.7725 / 49.6 | element 6 |
| 12 | 1040.33 | 7.66 | air |  |
| 13 | 96.55 | 15.58 | 1.713 / 53.8 | element 7 |
| 14 | 281.88 | 0.45 | air |  |
| 15 | 88.85 | 11 | 1.66672 / 48.3 | element 8 |
| 16 | 180.27 | 4.03 | air |  |
| 17 | 2233.13 | 6.55 | 1.7552 / 27.5 | element 9 |
| 18 | -348.46 | 6.18 | 1.84666 / 23.9 | element 10 |
| 19 | 58.73 | 7.92 | air |  |
| 20 | 361.2 | 10.41 | 1.7495 / 35.3 | element 11 |
| 21 | -143.41 | d21 | air |  |
| 22 | -282.08 | 9.04 | 1.60342 / 38 | element 12 |
| 23 | 1122.3 | 3.45 | 1.79952 / 42.2 | element 13 |
| 24 | 260.65 | 3.73 | air |  |
| 25 | 301.09 | 8.29 | 1.6398 / 34.5 | element 14 |
| 26 | -417.03 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 195.6 | mm | 0.782 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 238.6 | mm | 0.954 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is in the second lens group.
