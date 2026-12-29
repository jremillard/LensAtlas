# Zoom lens, 14 elements, 51.63 to 108.42 mm, f/3.65 to 4.65

- lens: US6606204B2/example-1
- source: US6606204B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.63 to 108.42
- f_number: 3.65 to 4.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle three-group zoom lens". It
has 14 elements with spherical surfaces only. The focal length is 51.63 to 108.42 mm at f/3.65 to
4.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 51.63 | 3.65 | not given | 53.6074 | 3.1963 | 60.021969 |
| 2 | 108.42 | 4.65 | not given | 2.9813 | 36.2025 | 77.403968 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1354 | 3 | 1.805 / 47.5 | element 1 |
| 2 | 38.4668 | 10.141 | air |  |
| 3 | 102.1953 | 3 | 1.805 / 47.5 | element 2 |
| 4 | 48.7562 | 10.2747 | air |  |
| 5 | -235.5113 | 3 | 1.805 / 47.5 | element 3 |
| 6 | 93.7017 | 6.2633 | 1.80497 / 24.8 | element 4 |
| 7 | -588.61 | 0.1 | air |  |
| 8 | 50.9462 | 5.9455 | 1.49001 / 61.7 | element 5 |
| 9 | 110.8892 | d9 | air |  |
| 10 | 91.6947 | 4.2861 | 1.497 / 81.6 | element 6 |
| 11 | -112.4358 | 0.1 | air |  |
| 12 | 41.906 | 6.4765 | 1.805 / 47.5 | element 7 |
| 13 | 422.9249 | 2.2218 | 1.60591 / 39.9 | element 8 |
| 14 | 22.6447 | 7.1568 | 1.497 / 81.6 | element 9 |
| 15 | -317.8376 | 2.7 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -70.8604 | 3.3671 | 1.80499 / 31.8 | element 10 |
| 18 | -29.3579 | 11.2852 | 1.805 / 42.3 | element 11 |
| 19 | 40.2511 | 1.8051 | air |  |
| 20 | -577.6538 | 3.2107 | 1.58369 / 61.8 | element 12 |
| 21 | -37.1108 | d21 | air |  |
| 22 | -39.4273 | 2 | 1.5472 / 46.2 | element 13 |
| 23 | 149.9025 | 8.7019 | 1.72085 / 55.5 | element 14 |
| 24 | -47.8278 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.63 | mm | 0.207 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 108.42 | mm | 0.434 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
