# Zoom lens, 14 elements, 1 to 5.955 mm, f/1.45

- lens: US4525036A/example-3
- source: US4525036A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.955
- f_number: 1.45
- half_field_deg: 26 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 5.955 mm at f/1.45, with a half field of 26
to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 12, at the distance s12 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | s12 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 26 | 0.094 | 3.006 | 0.404 | 0.289 | 0.034659 |
| 2 | 2.849 | 1.45 | not given | 2.048 | 0.768 | 0.688 | 0.573 | 0.034751 |
| 3 | 5.955 | 1.45 | 4.7 | 2.882 | 0.26 | 0.362 | 0.247 | 0.035887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.042 | 0.235 | 1.80518 / 25.4 | element 1 |
| 2 | 4.214 | 0.883 | 1.51633 / 64.1 | element 2 |
| 3 | -14.611 | 0.013 | air |  |
| 4 | 4 | 0.541 | 1.60311 / 60.7 | element 3 |
| 5 | 25.091 | d5 | air |  |
| 6 | 18.522 | 0.106 | 1.7725 / 49.6 | element 4 |
| 7 | 1.623 | 0.387 | air |  |
| 8 | -2.015 | 0.097 | 1.6968 / 55.5 | element 5 |
| 9 | 2.015 | 0.284 | 1.84666 / 23.9 | element 6 |
| 10 | -37.471 | d10 | air |  |
| 11 | -2.345 | 0.097 | 1.6968 / 55.5 | element 7 |
| 12 | -19.479 | d12 | air |  |
| 13 | 10.951 | 0.461 | 1.6968 / 55.5 | element 8 |
| 14 | -2.181 | 0.097 | air |  |
| 15 | 2.547 | 0.355 | 1.56384 / 60.7 | element 9 |
| 16 | -93.173 | 0.258 | air |  |
| 17 | -2.212 | 0.111 | 1.84666 / 23.9 | element 10 |
| 18 | -8.289 | 0.013 | air |  |
| 19 | 1.803 | 0.488 | 1.60311 / 60.7 | element 11 |
| 20 | -12.252 | 0.882 | air |  |
| 21 | -5.284 | 0.071 | 1.834 / 37.2 | element 12 |
| 22 | 1.216 | 0.255 | air |  |
| 23 | 11.581 | 0.266 | 1.51633 / 64.1 | element 13 |
| 24 | -1.688 | 0.013 | air |  |
| 25 | 1.387 | 0.408 | 1.51633 / 64.1 | element 14 |
| 26 | -8.544 | 0.799 | air |  |
| 27 | infinity | 0.532 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.849 | mm | 0.0114 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.955 | mm | 0.0238 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
