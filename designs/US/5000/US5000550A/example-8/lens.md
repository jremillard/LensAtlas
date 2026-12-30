# Zoom lens, 13 elements, 68 to 36 mm, f/2.83

- lens: US5000550A/example-8
- source: US5000550A
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68 to 36
- f_number: 2.83
- half_field_deg: 17.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 13 elements with spherical surfaces only. The focal length is 68 to 36 mm at f/2.83,
with a half field of 17.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 68 | 2.828 | 17.5 | 1.3 | 19.74 | 0.96 | 60.823509 |
| 2 | 52.17 | 2.828 | not given | 12.45 | 11.18 | 9.51 | 54.230093 |
| 3 | 36 | 2.828 | 31 | 34.62 | 2.63 | 18.06 | 47.61444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.332 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 58.219 | 4.91 | air |  |
| 3 | -401.106 | 3.84 | 1.72825 / 28.5 | element 2 |
| 4 | -81.77 | 4.92 | air |  |
| 5 | -95.574 | 2 | 1.883 / 40.8 | element 3 |
| 6 | 46.047 | 2.69 | air |  |
| 7 | 53.714 | 4.89 | 1.78472 / 25.7 | element 4 |
| 8 | 202.723 | d8 | air |  |
| 9 | 94.551 | 1.6 | 1.84666 / 23.9 | element 5 |
| 10 | 38.625 | 4.99 | 1.6968 / 55.5 | element 6 |
| 11 | -318.444 | 0.15 | air |  |
| 12 | 71.204 | 3.87 | 1.816 / 46.6 | element 7 |
| 13 | -184.839 | 0.15 | air |  |
| 14 | 37.294 | 3.99 | 1.60311 / 60.7 | element 8 |
| 15 | 52.421 | d15 | air |  |
| 16 | -261.253 | 2.18 | 1.78472 / 25.7 | element 9 |
| 17 | -64.727 | 1.5 | 1.6968 / 55.5 | element 10 |
| 18 | 71.914 | 2 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -62.361 | 1.6 | 1.78472 / 25.7 | element 11 |
| 21 | 48.251 | 2.04 | air |  |
| 22 | -197.815 | 2.54 | 1.7725 / 49.6 | element 12 |
| 23 | -54.118 | 0.15 | air |  |
| 24 | 66.696 | 4.94 | 1.816 / 46.6 | element 13 |
| 25 | -62.862 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68 | mm | 0.272 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 52.17 | mm | 0.209 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
