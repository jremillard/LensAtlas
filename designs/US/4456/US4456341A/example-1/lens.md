# Zoom lens, 13 elements, 71 to 149.1 mm, f/4

- lens: US4456341A/example-1
- source: US4456341A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71 to 149.1
- f_number: 4
- half_field_deg: 17.2 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 71 to 149.1 mm at f/4, with a half field of 17.2 to 8.2
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71 | 4 | 17.2 | 2.05 | 23.63 | 7.41 | 36.524041 |
| 2 | 102.24 | 4 | not given | 15.47 | 14.61 | 3.01 | 36.531042 |
| 3 | 149.1 | 4 | 8.2 | 25.06 | 1.08 | 6.95 | 36.527623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.99 | 2.4 | 1.84666 / 23.9 | element 1 |
| 2 | 45.8 | 7 | 1.61117 / 55.9 | element 2 |
| 3 | -916.83 | 0.15 | air |  |
| 4 | 91.45 | 4 | 1.54771 / 62.9 | element 3 |
| 5 | 611.6 | d5 | air |  |
| 6 | -212.28 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 35.9 | 4.69 | air |  |
| 8 | -41.94 | 1.5 | 1.61484 / 51.2 | element 5 |
| 9 | 40.68 | 3.3 | 1.84666 / 23.9 | element 6 |
| 10 | -603.21 | d10 | air |  |
| 11 | 110.53 | 5.1 | 1.54739 / 53.6 | element 7 |
| 12 | -27.63 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -49.24 | d13 | air |  |
| 14 | 35.84 | 4 | 1.48749 / 70.1 | element 9 |
| 15 | 132.29 | 0.15 | air |  |
| 16 | 40.36 | 2.5 | 1.49831 / 65 | element 10 |
| 17 | 78.92 | 0.7 | air |  |
| 18 | 109.87 | 1.6 | 1.80518 / 25.4 | element 11 |
| 19 | 68.63 | 42.92 | air |  |
| 20 | -18.77 | 1.6 | 1.717 / 47.3 | element 12 |
| 21 | -37.74 | 0.15 | air |  |
| 22 | 99.87 | 3.3 | 1.58875 / 51.2 | element 13 |
| 23 | -95.85 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71 | mm | 0.284 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 102.24 | mm | 0.409 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 149.1 | mm | 0.596 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
