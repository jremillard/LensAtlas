# Zoom lens, 13 elements, 70.96 to 149.07 mm, f/4

- lens: US4456341A/example-2
- source: US4456341A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.96 to 149.07
- f_number: 4
- half_field_deg: 17.2 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 70.96 to 149.07 mm at f/4, with a half field of 17.2 to
8.2 degrees. The table gives 3 positions.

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
| 1 | 70.96 | 4 | 17.2 | 1.76 | 25.68 | 11.27 | 37.183212 |
| 2 | 106.5 | 4 | not given | 20.98 | 14.64 | 3.09 | 37.190964 |
| 3 | 149.07 | 4 | 8.2 | 32.1 | 1.24 | 5.38 | 37.188964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.29 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 54.8 | 7.03 | 1.60311 / 60.7 | element 2 |
| 3 | -1926.63 | 0.15 | air |  |
| 4 | 110.5 | 3.5 | 1.51633 / 64.1 | element 3 |
| 5 | 2461.28 | d5 | air |  |
| 6 | -224.3 | 1.5 | 1.72 / 50.2 | element 4 |
| 7 | 42.63 | 3.62 | air |  |
| 8 | -49.27 | 1.5 | 1.63854 / 55.4 | element 5 |
| 9 | 42.79 | 3.3 | 1.80518 / 25.4 | element 6 |
| 10 | -468.54 | d10 | air |  |
| 11 | 117.14 | 5.1 | 1.50137 / 56.4 | element 7 |
| 12 | -31.43 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -51.46 | d13 | air |  |
| 14 | 30.33 | 4 | 1.49831 / 65 | element 9 |
| 15 | 146.51 | 0.15 | air |  |
| 16 | 36.72 | 2.6 | 1.49831 / 65 | element 10 |
| 17 | 74.61 | 0.74 | air |  |
| 18 | 242.37 | 1.6 | 1.80518 / 25.4 | element 11 |
| 19 | 76.89 | 37.73 | air |  |
| 20 | -16.65 | 1.6 | 1.66672 / 48.3 | element 12 |
| 21 | -36.67 | 0.15 | air |  |
| 22 | 99.32 | 3.3 | 1.59551 / 39.2 | element 13 |
| 23 | -99.32 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.96 | mm | 0.284 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 106.5 | mm | 0.426 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 149.07 | mm | 0.596 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
