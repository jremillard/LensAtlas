# Zoom lens, 12 elements, 8.2 to 46.8 mm, f/1.4

- lens: US5221995A/example-2
- source: US5221995A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 46.8
- f_number: 1.4
- half_field_deg: 27 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 8.2 to 46.8 mm at f/1.4, with a half field of 27 to 4.7
degrees. The table gives 3 positions.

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
| 1 | 8.2 | 1.4 | 27 | 1.5 | 26.45 | 1.24 | 5.897179 |
| 2 | 28 | 1.4 | not given | 20.43 | 3.52 | 5.25 | 5.89459 |
| 3 | 46.8 | 1.4 | 4.7 | 25 | 3.5 | 0.7 | 5.895466 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.783 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 40.249 | 7.65 | 1.60311 / 60.7 | element 2 |
| 3 | -177.604 | 0.1 | air |  |
| 4 | 32.01 | 5.32 | 1.6968 / 55.5 | element 3 |
| 5 | 98.446 | d5 | air |  |
| 6 | -407.26 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 10.496 | 3.8 | air |  |
| 8 | -40.111 | 1 | 1.6516 / 58.5 | element 5 |
| 9 | 25.806 | 0.1 | air |  |
| 10 | 17.639 | 2.51 | 1.84666 / 23.9 | element 6 |
| 11 | 70.991 | d11 | air |  |
| 12 | -25.926 | 1 | 1.48749 / 70.2 | element 7 |
| 13 | -672.59 | d13 | air |  |
| 14 | 61.746 | 3.44 | 1.6968 / 55.5 | element 8 |
| 15 | -21.022 | 0.1 | air |  |
| 16 | 15.532 | 3.34 | 1.7725 / 49.6 | element 9 |
| 17 | -301.571 | 0.68 | air |  |
| 18 | -38.376 | 1 | 1.80518 / 25.4 | element 10 |
| 19 | 42.543 | 1.23 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 7.45 | air | stop |
| 23 | 20.574 | 2.07 | 1.84666 / 23.9 | element 11 |
| 24 | 8.254 | 1.13 | air |  |
| 25 | 10.629 | 3.37 | 1.6968 / 55.5 | element 12 |
| 26 | -24.833 | 0.5 | air |  |
| 27 | infinity | 4.7 | 1.49782 / 66.8 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 46.8 | mm | 0.187 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
