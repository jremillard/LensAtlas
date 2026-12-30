# Zoom lens, 10 elements, 100 to 171.6 mm, f/4.6 to 5.7

- lens: US4735493A/example-6
- source: US4735493A
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 171.6
- f_number: 4.6 to 5.7
- half_field_deg: 38.2 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wipe-angle zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 100 to 171.6 mm at f/4.6 to 5.7,
with a half field of 38.2 to 24.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.6 | 38.2 | 51.39 | 24.311 | 136.990101 |
| 2 | 132.7 | not given | not given | 22.542 | 11.92 | 168.336773 |
| 3 | 171.6 | 5.7 | 24.4 | 3.538 | 5.307 | 203.630057 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 266.028 | 10.47 | 1.6134 / 43.8 | element 1 |
| 2 | 858.511 | 0.35 | air |  |
| 3 | 214.852 | 4.78 | 1.7859 / 44.2 | element 2 |
| 4 | 58.924 | 24.64 | air |  |
| 5 | -494.705 | 4.42 | 1.7859 / 44.2 | element 3 |
| 6 | 102.987 | 6.05 | air |  |
| 7 | 94.265 | 13.67 | 1.80518 / 25.4 | element 4 |
| 8 | 730.947 | d8 | air |  |
| 9 | 187.246 | 17.34 | 1.6968 / 55.5 | element 5 |
| 10 | -79.649 | 4.79 | 1.80518 / 25.4 | element 6 |
| 11 | -226.562 | d11 | air |  |
| 12 | 64.034 | 23 | 1.72047 / 34.7 | element 7 |
| 13 | -82.539 | 3.96 | 1.8061 / 40.9 | element 8 |
| 14 | -10637.4 | 4.35 | air |  |
| 15 | -164.428 | 3.54 | 1.72825 / 28.5 | element 9 |
| 16 | 55.987 | 2.62 | air |  |
| 17 | 377.558 | 19.86 | 1.52542 / 64.5 | element 10 |
| 18 | -65.259 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 132.7 | mm | 0.531 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 171.6 | mm | 0.686 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is usually within or just in front of the rear group
  (surface 12 on) and moves with it.
