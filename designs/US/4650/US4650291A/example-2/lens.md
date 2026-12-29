# Zoom lens, 15 elements, 81.39 to 195.53 mm, f/4

- lens: US4650291A/example-2
- source: US4650291A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.39 to 195.53
- f_number: 4
- half_field_deg: 14.9 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 81.39 to 195.53 mm at f/4, with a half field of 14.9 to 6.3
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 81.39 | 4 | 14.9 | 3.04 | 37.29 | 8.98 | 46.071117 |
| 2 | 126.81 | 4 | not given | 25.34 | 22.95 | 3.72 | 46.071032 |
| 3 | 195.53 | 4 | 6.3 | 39.38 | 1.26 | 13.06 | 46.07173 |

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
| 14 | infinity | 1.4 | air | stop |
| 15 | 47.86 | 3.5 | 1.58267 / 46.4 | element 9 |
| 16 | -863.62 | 0.15 | air |  |
| 17 | 44.11 | 7.68 | 1.61272 / 58.7 | element 10 |
| 18 | 279.75 | 2.96 | air |  |
| 19 | -396.11 | 4.67 | 1.72825 / 28.5 | element 11 |
| 20 | 39.49 | 9.11 | air |  |
| 21 | 69.38 | 3 | 1.6668 / 33 | element 12 |
| 22 | 97.08 | 2.18 | 1.48749 / 70.1 | element 13 |
| 23 | 27.75 | 34.08 | air |  |
| 24 | 67.11 | 5.8 | 1.51742 / 52.4 | element 14 |
| 25 | -52.1 | 2.02 | 1.83481 / 42.7 | element 15 |
| 26 | -128.37 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.39 | mm | 0.326 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 126.81 | mm | 0.507 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 195.53 | mm | 0.782 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range of 2ω in the wrong order, the small angle first.
