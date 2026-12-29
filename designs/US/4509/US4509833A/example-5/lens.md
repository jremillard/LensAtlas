# Zoom lens, 14 elements, 100 to 256.6 mm, f/4.5 to 5.6

- lens: US4509833A/example-5
- source: US4509833A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 256.6
- f_number: 4.5 to 5.6
- half_field_deg: 34.1 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 14 elements with spherical surfaces only. The focal length is 100 to 256.6 mm at f/4.5
to 5.6, with a half field of 34.1 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d22 | d27 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 34.1 | 113.34 | 3.02 | 114.514028 |
| 2 | 189.5 | not given | not given | 33.01 | 44.18 | 132.187405 |
| 3 | 256.6 | 5.6 | 14.75 | 9.48 | 73.96 | 144.954261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 410.83 | 10.38 | 1.60311 / 60.7 | element 1 |
| 2 | 428129.31 | 0.41 | air |  |
| 3 | 197.61 | 5.28 | 1.804 / 46.6 | element 2 |
| 4 | 61.25 | 22.91 | air |  |
| 5 | 703.84 | 12.29 | 1.63636 / 35.4 | element 3 |
| 6 | -165.6 | 2.12 | air |  |
| 7 | -147.03 | 3.86 | 1.816 / 46.6 | element 4 |
| 8 | 243.74 | 3.95 | air |  |
| 9 | 99.78 | 7.67 | 1.84666 / 23.9 | element 5 |
| 10 | 172.28 | d10 | air |  |
| 11 | 125.9 | 14.67 | 1.7725 / 49.6 | element 6 |
| 12 | 1004.63 | 6.74 | air |  |
| 13 | 83.73 | 11.39 | 1.713 / 53.8 | element 7 |
| 14 | 246.96 | 0.39 | air |  |
| 15 | 75.42 | 9.21 | 1.60311 / 60.7 | element 8 |
| 16 | 159.97 | 3.35 | air |  |
| 17 | 1359.46 | 7.67 | 1.84666 / 23.9 | element 9 |
| 18 | 53.51 | 7.87 | air |  |
| 19 | 229.88 | 14.77 | 1.7495 / 35.3 | element 10 |
| 20 | -158.7 | 0.47 | air |  |
| 21 | 3127.8 | 6.26 | 1.60342 / 38 | element 11 |
| 22 | infinity | d22 | air |  |
| 23 | 513.73 | 5.96 | 1.5927 / 35.3 | element 12 |
| 24 | -136.52 | 4.61 | 1.7859 / 44.2 | element 13 |
| 25 | 167.57 | 21.82 | air |  |
| 26 | 232.93 | 6.02 | 1.6398 / 34.5 | element 14 |
| 27 | 3087.68 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 189.5 | mm | 0.758 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 256.6 | mm | 1.03 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is inside the second lens group, which begins with surface 11.
- The patent prints "D20 - 0.47" where all other lines have an equals sign.
