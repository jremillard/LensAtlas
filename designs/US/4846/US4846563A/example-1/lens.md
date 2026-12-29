# Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4

- lens: US4846563A/example-1
- source: US4846563A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.6 to 2.4
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens of large aperture ratio".
It has 14 elements with spherical surfaces only. The focal length is 1 to 5.56 mm at f/1.6 to 2.4,
with a half field of 23.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 23.8 | 0.091 | 1.5019 | 0.2359 | 1.143292 |
| 2 | 5.56 | 2.4 | not given | 1.5119 | 0.2231 | 0.0938 | 1.142915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9342 | 0.0945 | 1.80518 / 25.4 | element 1 |
| 2 | 2.3937 | 0.4961 | 1.51633 / 64.1 | element 2 |
| 3 | -10.2228 | 0.0118 | air |  |
| 4 | 2.1189 | 0.3622 | 1.60311 / 60.7 | element 3 |
| 5 | 11.8103 | d5 | air |  |
| 6 | 5.1504 | 0.063 | 1.6968 / 55.5 | element 4 |
| 7 | 0.9067 | 0.2717 | air |  |
| 8 | -1.1671 | 0.063 | 1.6968 / 55.5 | element 5 |
| 9 | 1.1671 | 0.2441 | 1.84666 / 23.9 | element 6 |
| 10 | 11.5367 | d10 | air |  |
| 11 | -2.2007 | 0.063 | 1.713 / 53.8 | element 7 |
| 12 | -50.7152 | d12 | air |  |
| 13 | 9.2253 | 0.3465 | 1.6968 / 55.5 | element 8 |
| 14 | -1.7144 | 0.0787 | air |  |
| 15 | infinity | 0.1575 | air | stop |
| 16 | 2.7254 | 0.2913 | 1.65844 / 50.9 | element 9 |
| 17 | -11.0099 | 0.1417 | air |  |
| 18 | -1.8215 | 0.0866 | 1.84666 / 23.9 | element 10 |
| 19 | -7.3111 | 0.0118 | air |  |
| 20 | 1.634 | 0.252 | 1.56384 / 60.7 | element 11 |
| 21 | 6.1695 | 0.8189 | air |  |
| 22 | 2.57 | 0.063 | 1.834 / 37.2 | element 12 |
| 23 | 1.2021 | 0.1024 | air |  |
| 24 | 1.8982 | 0.2362 | 1.51633 / 64.1 | element 13 |
| 25 | -2.9332 | 0.0118 | air |  |
| 26 | 3.6846 | 0.2283 | 1.51742 / 52.4 | element 14 |
| 27 | -15.6427 | 0.315 | air |  |
| 28 | infinity | 0.4331 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.56 | mm | 0.0222 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
