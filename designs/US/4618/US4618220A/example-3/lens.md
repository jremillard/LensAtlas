# Zoom lens, 11 elements, 103 to 197 mm, f/4.5

- lens: US4618220A/example-3
- source: US4618220A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 197
- f_number: 4.5
- half_field_deg: 12 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 103 to 197 mm at f/4.5, with a half field of 12 to 6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 12 | 1.43 | 12.6 | 4 | 39.407258 |
| 2 | 150.35 | 4.5 | not given | 44.1 | 7.17 | 2.32 | 39.42022 |
| 3 | 197 | 4.5 | 6 | 66.09 | 1.83 | 4 | 39.389452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.19 | 2.5 | 1.76182 / 26.6 | element 1 |
| 2 | 61.12 | 1.2 | air |  |
| 3 | 62.09 | 9 | 1.60729 / 49.2 | element 2 |
| 4 | -335 | d4 | air |  |
| 5 | -112.4 | 1.6 | 1.713 / 53.8 | element 3 |
| 6 | 111.92 | 4.7 | air |  |
| 7 | -89.96 | 1.6 | 1.6968 / 55.5 | element 4 |
| 8 | 32.55 | 4 | 1.80518 / 25.4 | element 5 |
| 9 | 118.98 | d9 | air |  |
| 10 | 184.12 | 6.8 | 1.58904 / 53.2 | element 6 |
| 11 | -28.94 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | -44.98 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 41.4 | 7 | 1.61117 / 55.9 | element 8 |
| 15 | -226.83 | 0.9 | air |  |
| 16 | -108.81 | 1.9 | 1.84666 / 23.9 | element 9 |
| 17 | 978.6 | 65.28 | air |  |
| 18 | -24.67 | 1.78 | 1.6968 / 55.5 | element 10 |
| 19 | -47.73 | 0.15 | air |  |
| 20 | 91.58 | 3.6 | 1.5927 / 35.3 | element 11 |
| 21 | -14415.58 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 150.35 | mm | 0.601 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 197 | mm | 0.788 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
