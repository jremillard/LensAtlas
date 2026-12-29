# Zoom lens, 15 elements, 50 to 295.2 mm, f/4.5

- lens: US4189213A/example-3
- source: US4189213A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 295.2
- f_number: 4.5
- half_field_deg: 24.3 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 50 to 295.2 mm at f/4.5, with a half field of 24.3 to
4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 18, at the distance s18 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | s18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 4.5 | 24.3 | 1.879 | 102.313 | 3.249 | 1.249 | 39.732037 |
| 2 | 122.458 | 4.5 | not given | 41.998 | 47.342 | 18.099 | 16.099 | 39.733847 |
| 3 | 295.2 | 4.5 | 4.03 | 66.699 | 0.629 | 40.111 | 38.111 | 39.734958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.3 | 2 | 1.7495 / 35 | element 1 |
| 2 | 112 | 12.5 | 1.50032 / 81.9 | element 2 |
| 3 | -401.4 | 0.2 | air |  |
| 4 | 107.8 | 8.5 | 1.52 / 70.1 | element 3 |
| 5 | 2970.199 | d5 | air |  |
| 6 | 3512.5 | 2 | 1.713 / 53.9 | element 4 |
| 7 | 48.5 | 9.6 | air |  |
| 8 | -62.15 | 3.5 | 1.66998 / 39.2 | element 5 |
| 9 | -48.31 | 2 | 1.56384 / 60.8 | element 6 |
| 10 | 63.04 | 5.1 | 1.80518 / 25.5 | element 7 |
| 11 | 447.757 | d11 | air |  |
| 12 | 139.6 | 5.2 | 1.52 / 70.1 | element 8 |
| 13 | -109.444 | 0.2 | air |  |
| 14 | 109 | 4.5 | 1.52 / 70.1 | element 9 |
| 15 | -208.886 | 0.2 | air |  |
| 16 | 158.1 | 6.3 | 1.52 / 70.1 | element 10 |
| 17 | -70.59 | 2 | 1.80518 / 25.5 | element 11 |
| 18 | -393.102 | d18 | air |  |
| 19 | -116.3 | 2 | 1.713 / 53.9 | element 12 |
| 20 | 99.709 | 0.963 | air |  |
| 21 | 33.76 | 5.2 | 1.56732 / 42.8 | element 13 |
| 22 | 82.393 | 54.7 | air |  |
| 23 | -20.4 | 2.3 | 1.76684 / 46.6 | element 14 |
| 24 | -33.267 | 0.2 | air |  |
| 25 | 75.25 | 5.2 | 1.51823 / 59 | element 15 |
| 26 | -124.176 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.732 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 122.458 | mm | 0.49 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.732 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 295.2 | mm | 1.18 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.732 | mm | 0.159 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
