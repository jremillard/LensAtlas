# Zoom lens, 14 elements, 1 to 5.95 mm, f/1.47

- lens: US4659187A/lens-table-1
- source: US4659187A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.95
- f_number: 1.47
- half_field_deg: 26.1 to 4.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens using elements made of plastic
materials". It has 14 elements with spherical surfaces only. The focal length is 1 to 5.95 mm at
f/1.47, with a half field of 26.1 to 4.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.47 | 26.1 | 0.105 | 3.65 | 0.019 | 1.32127 |
| 2 | 3.5 | 1.47 | not given | 2.81 | 0.595 | 0.369 | 1.321675 |
| 3 | 5.95 | 1.47 | 4.71 | 3.51 | 0.239 | 0.029 | 1.320778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.283 | 0.19 | 1.80518 / 25.4 | element 1 |
| 2 | 4.845 | 0.98 | 1.51633 / 64.1 | element 2 |
| 3 | -14.68 | 0.02 | air |  |
| 4 | 4.321 | 0.62 | 1.49171 / 57.4 | element 3 |
| 5 | 28.962 | d5 | air |  |
| 6 | -34.177 | 0.1 | 1.713 / 53.8 | element 4 |
| 7 | 2.164 | 0.42 | air |  |
| 8 | -3.027 | 0.1 | 1.713 / 53.8 | element 5 |
| 9 | 1.903 | 0.34 | 1.80518 / 25.4 | element 6 |
| 10 | 30.018 | d10 | air |  |
| 11 | -2.122 | 0.12 | 1.713 / 53.8 | element 7 |
| 12 | -6.297 | d12 | air |  |
| 13 | infinity | 0.27 | air | stop |
| 14 | 9.767 | 0.36 | 1.691 / 54.8 | element 8 |
| 15 | -2.818 | 0.09 | air |  |
| 16 | 2.911 | 0.32 | 1.60311 / 60.7 | element 9 |
| 17 | -17.532 | 0.02 | air |  |
| 18 | 2.076 | 0.36 | 1.60311 / 60.7 | element 10 |
| 19 | 12.31 | 0.11 | air |  |
| 20 | -5.198 | 0.09 | 1.80518 / 25.4 | element 11 |
| 21 | 4.627 | 0.96 | air |  |
| 22 | 47.401 | 0.09 | 1.80518 / 25.4 | element 12 |
| 23 | 1.797 | 0.22 | air |  |
| 24 | 5.734 | 0.36 | 1.60738 / 56.8 | element 13 |
| 25 | -1.955 | 0.02 | air |  |
| 26 | 1.804 | 0.27 | 1.58875 / 51.2 | element 14 |
| 27 | 7.375 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 3.5 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 5.95 | mm | 0.0238 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
