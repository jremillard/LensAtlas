# Zoom lens, 14 elements, 10.8 to 81.8 mm, f/1.6 to 1.8

- lens: US4763998A/example-10
- source: US4763998A
- example: Example 10, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.8 to 81.8
- f_number: 1.6 to 1.8
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 10.8 to 81.8 mm at f/1.6 to 1.8, with a half field of
27.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.8 | 1.6 | 27.4 | 1.997 | 25.223 | 16.787 | 5 | 6.306407 |
| 2 | 81.8 | 1.8 | not given | 26.338 | 0.882 | 1.036 | 20.751 | 6.277455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.99 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 48.72 | 8 | 1.60311 / 60.7 | element 2 |
| 3 | -106.25 | 0.15 | air |  |
| 4 | 31.35 | 4.3 | 1.62299 / 58.2 | element 3 |
| 5 | 63.09 | d5 | air |  |
| 6 | -100.99 | 1.1 | 1.7725 / 49.6 | element 4 |
| 7 | 19.74 | 4.26 | air |  |
| 8 | -31.02 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 19.71 | 4 | 1.84666 / 23.9 | element 6 |
| 10 | 170.54 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 160.59 | 1.2 | 1.84666 / 23.9 | element 7 |
| 13 | 29.84 | 6 | 1.6935 / 53.2 | element 8 |
| 14 | -35.49 | 0.15 | air |  |
| 15 | 43.14 | 4 | 1.7725 / 49.6 | element 9 |
| 16 | -115.44 | d16 | air |  |
| 17 | -27.55 | 1.2 | 1.7725 / 49.6 | element 10 |
| 18 | 99.14 | 8.15 | air |  |
| 19 | 664.99 | 4.6 | 1.63636 / 35.4 | element 11 |
| 20 | -28.7 | 10.93 | air |  |
| 21 | -487.44 | 1.2 | 1.84666 / 23.9 | element 12 |
| 22 | 24.54 | 0.48 | air |  |
| 23 | 30.12 | 6 | 1.48749 / 70.2 | element 13 |
| 24 | -26.61 | 0.15 | air |  |
| 25 | 21.22 | 4.3 | 1.48749 / 70.2 | element 14 |
| 26 | -981.01 | 5 | air |  |
| 27 | infinity | 5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.8 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 81.8 | mm | 0.327 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
