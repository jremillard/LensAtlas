# Zoom lens, 7 elements, 39.149 to 40.721 mm, f/4 to 0.11

- lens: US4974948A/table-1
- source: US4974948A
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.149 to 40.721
- f_number: 4 to 0.11
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 7 elements with spherical surfaces only. The focal length is 39.149 to 40.721
mm at f/4 to 0.11. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 39.149 | 4 | not given | 2.05 | 15.137248 |
| 2 | 39.916 | not given | not given | 4.92 | 12.825004 |
| 3 | 40.721 | 0.112 | not given | 7.81 | 10.403503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.28 | 3.29 | 1.8044 / 39.6 | element 1 |
| 2 | 52.26 | 0.1 | air |  |
| 3 | 13.14 | 4.7 | 1.79952 / 42.2 | element 2 |
| 4 | 39.37 | 1.1 | 1.80518 / 25.4 | element 3 |
| 5 | 8.69 | 11.14 | air |  |
| 6 | -9.41 | 1.7 | 1.80518 / 25.4 | element 4 |
| 7 | -13.36 | 0.2 | air |  |
| 8 | -44.38 | 3.52 | 1.6968 / 55.5 | element 5 |
| 9 | -14.9 | 0.1 | air |  |
| 10 | 41.2 | 4 | 1.6968 / 55.5 | element 6 |
| 11 | 42.56 | d11 | air |  |
| 12 | -391.39 | 2.5 | 1.713 / 53.9 | element 7 |
| 13 | -76.59 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.149 | mm | 0.157 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 39.916 | mm | 0.16 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 40.721 | mm | 0.163 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
