# Zoom lens, 15 elements, 1 to 7.609 mm, f/1.4

- lens: US4240698A/embodiment-2
- source: US4240698A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.609
- f_number: 1.4
- half_field_deg: 25 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 7.609 mm at f/1.4, with a half field of 25 to
3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25 | 0.252 | 5.068 | 0.283 | 1.234143 |
| 2 | 3.444 | 1.4 | not given | 3.683 | 1.207 | 0.712 | 1.234622 |
| 3 | 7.609 | 1.4 | 3.5 | 4.927 | 0.393 | 0.283 | 1.234712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.416 | 0.39 | 1.80518 / 25.4 | element 1 |
| 2 | 6.429 | 0.425 | air |  |
| 3 | 6.874 | 1.508 | 1.60311 / 60.7 | element 2 |
| 4 | -15.622 | 0.013 | air |  |
| 5 | 5.451 | 0.78 | 1.6935 / 53.3 | element 3 |
| 6 | 9.716 | d6 | air |  |
| 7 | 6.002 | 0.13 | 1.713 / 53.9 | element 4 |
| 8 | 1.894 | 0.65 | air |  |
| 9 | -2.531 | 0.13 | 1.66672 / 48.3 | element 5 |
| 10 | 2.308 | 0.448 | 1.80518 / 25.4 | element 6 |
| 11 | 41.498 | d11 | air |  |
| 12 | -2.986 | 0.13 | 1.62299 / 58.2 | element 7 |
| 13 | 5.767 | 0.247 | 1.80518 / 25.4 | element 8 |
| 14 | 25.004 | d14 | air |  |
| 15 | -12.019 | 0.325 | 1.60311 / 60.7 | element 9 |
| 16 | -3.274 | 0.013 | air |  |
| 17 | 11.249 | 0.325 | 1.60311 / 60.7 | element 10 |
| 18 | -8.116 | 0.13 | air |  |
| 19 | infinity | 1.43 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.78 | air |  |
| 21 | 2.347 | 0.65 | 1.60311 / 60.7 | element 11 |
| 22 | -7.689 | 0.105 | air |  |
| 23 | -3.919 | 0.131 | 1.80518 / 25.4 | element 12 |
| 24 | 5.936 | 1.32 | air |  |
| 25 | 7.076 | 0.516 | 1.62374 / 47.1 | element 13 |
| 26 | -2.974 | 0.085 | air |  |
| 27 | 3.487 | 0.352 | 1.62374 / 47.1 | element 14 |
| 28 | -12.721 | 0.153 | air |  |
| 29 | -2.885 | 0.13 | 1.80518 / 25.4 | element 15 |
| 30 | -15.663 | 0.163 | air |  |
| 31 | infinity | 0.884 | 1.63854 / 55.4 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 3.444 | mm | 0.0138 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 7.609 | mm | 0.0304 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is printed as "1:14", a misprint of 1:1.4.
