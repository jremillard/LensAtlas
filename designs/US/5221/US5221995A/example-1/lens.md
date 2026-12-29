# Zoom lens, 12 elements, 8.24 to 46.56 mm, f/1.4

- lens: US5221995A/example-1
- source: US5221995A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 46.56
- f_number: 1.4
- half_field_deg: 25.9 to 4.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 8.24 to 46.56 mm at f/1.4, with a half field of 25.9 to
4.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 8.24 | 1.4 | 25.9 | 0.8 | 21.88 | 2.38 | 7.699011 |
| 2 | 28 | 1.4 | not given | 18.18 | 2.88 | 4 | 7.698412 |
| 3 | 46.56 | 1.4 | 4.8 | 22.42 | 1.76 | 0.88 | 7.69446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.302 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 32.794 | 8.06 | 1.60311 / 60.7 | element 2 |
| 3 | -2218.267 | 0.1 | air |  |
| 4 | 29.816 | 5.17 | 1.6968 / 55.5 | element 3 |
| 5 | 89.31 | d5 | air |  |
| 6 | 53.839 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 8.18 | 4.25 | air |  |
| 8 | -22.22 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 33.489 | 0.1 | air |  |
| 10 | 18.842 | 2.69 | 1.84666 / 23.9 | element 6 |
| 11 | -132.129 | d11 | air |  |
| 12 | -27.391 | 1 | 1.76182 / 26.5 | element 7 |
| 13 | 8843.326 | d13 | air |  |
| 14 | 55.233 | 5.5 | 1.7725 / 49.6 | element 8 |
| 15 | -21.688 | 0.1 | air |  |
| 16 | 15.967 | 3.47 | 1.6516 / 58.5 | element 9 |
| 17 | 278.837 | 1.18 | air |  |
| 18 | -28.952 | 3.7 | 1.80518 / 25.4 | element 10 |
| 19 | -294.547 | 0.77 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 6.42 | air | stop |
| 23 | 19.433 | 1 | 1.80518 / 25.4 | element 11 |
| 24 | 9.628 | 0.39 | air |  |
| 25 | 12.472 | 2.73 | 1.6968 / 55.5 | element 12 |
| 26 | -38.351 | 0.5 | air |  |
| 27 | infinity | 4.7 | 1.49782 / 66.8 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 46.56 | mm | 0.186 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
