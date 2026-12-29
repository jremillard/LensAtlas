# Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2 to 2.8

- lens: US5543969A/embodiment-3
- source: US5543969A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 2 to 2.8
- half_field_deg: 26.6 to 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/2 to 2.8, with a
half field of 26.6 to 9.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 2 | 26.6 | 3.6 | 19.58 | 1.5 | 0.011179 |
| 2 | 12 | 2.4 | 13.9 | 10.34 | 8.05 | 6.29 | 0.009775 |
| 3 | 17.5 | 2.8 | 9.7 | 9.99 | 3 | 11.71 | -0.01798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.595 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 36.114 | 0 | air |  |
| 3 | 36.114 | 2.85 | 1.6968 / 55.5 | element 2 |
| 4 | -346.993 | d4 | air |  |
| 5 | 18.487 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 5.744 | 3.46 | air |  |
| 7 | -14.666 | 1 | 1.7725 / 49.6 | element 4 |
| 8 | 31.999 | 0.1 | air |  |
| 9 | 14.503 | 2.3 | 1.84666 / 23.8 | element 5 |
| 10 | -319.236 | d10 | air |  |
| 11 | -309.023 | 1.92 | 1.6968 / 55.5 | element 6 |
| 12 | -19.418 | 0.1 | air |  |
| 13 | 14.518 | 3.1 | 1.7725 / 49.6 | element 7 |
| 14 | -106.483 | 0.36 | air |  |
| 15 | -26.562 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 26.562 | 2.16 | air |  |
| 17 | 17.284 | 3.5 | 1.80518 / 25.4 | element 9 |
| 18 | 10.313 | 0.46 | air |  |
| 19 | 18.044 | 2.4 | 1.7725 / 49.6 | element 10 |
| 20 | -18.044 | d20 | air |  |
| 21 | infinity | 17 | 1.49782 / 66.8 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
