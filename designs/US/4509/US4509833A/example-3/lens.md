# Zoom lens, 13 elements, 100 to 283.5 mm, f/4

- lens: US4509833A/example-3
- source: US4509833A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 283.5
- f_number: 4
- half_field_deg: 36.8 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 13 elements with spherical surfaces only. The focal length is 100 to 283.5 mm at f/4,
with a half field of 36.8 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d20 | d25 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.8 | 144.2 | 5.09 | 123.663526 |
| 2 | 193 | 4 | not given | 39.04 | 18.61 | 177.773301 |
| 3 | 283.5 | 4 | 14.7 | 2.53 | 31.3 | 228.599945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 495.87 | 15.2 | 1.60311 / 60.7 | element 1 |
| 2 | -38187.12 | 0.52 | air |  |
| 3 | 249.74 | 6.65 | 1.804 / 46.6 | element 2 |
| 4 | 75.16 | 30.53 | air |  |
| 5 | 967.89 | 15.67 | 1.63636 / 35.4 | element 3 |
| 6 | -208.45 | 3.47 | air |  |
| 7 | -186.58 | 4.86 | 1.816 / 46.6 | element 4 |
| 8 | 316.15 | 4.14 | air |  |
| 9 | 124.36 | 10.02 | 1.80518 / 25.4 | element 5 |
| 10 | 230.15 | d10 | air |  |
| 11 | 138.09 | 13.1 | 1.7725 / 49.6 | element 6 |
| 12 | 1176.37 | 7.43 | air |  |
| 13 | 92.8 | 12.45 | 1.713 / 53.8 | element 7 |
| 14 | 274.72 | 0.43 | air |  |
| 15 | 85.39 | 11.13 | 1.60311 / 60.7 | element 8 |
| 16 | 177.61 | 4.86 | air |  |
| 17 | 2691.12 | 8.77 | 1.84666 / 23.9 | element 9 |
| 18 | 58.45 | 10.33 | air |  |
| 19 | 275.05 | 11.35 | 1.7495 / 35.3 | element 10 |
| 20 | -153.55 | d20 | air |  |
| 21 | -513.47 | 6.56 | 1.60342 / 38 | element 11 |
| 22 | -129.83 | 5.09 | 1.79952 / 42.2 | element 12 |
| 23 | 199.9 | 7.75 | air |  |
| 24 | 219.88 | 8.81 | 1.6398 / 34.5 | element 13 |
| 25 | -401.32 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 193 | mm | 0.772 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 283.5 | mm | 1.13 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is in the second lens group.
