# Zoom lens, 16 elements, 1 to 9.38 mm, f/1.24 to 1.75

- lens: US5050972A/example-6
- source: US5050972A
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 9.38
- f_number: 1.24 to 1.75
- half_field_deg: 25.65 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 1 to 9.38 mm at f/1.24 to 1.75, with a half field of 25.65 to
2.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.24 | 25.65 | 0.164 | 4.387 | 0.352 | 0.56397 |
| 2 | 9.38 | 1.75 | 2.95 | 4.3 | 0.39 | 0.213 | 0.572287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.793 | 0.284 | 1.8058 / 25.4 | element 1 |
| 2 | 5.846 | 1.056 | 1.60311 / 60.7 | element 2 |
| 3 | -15.311 | 0.022 | air |  |
| 4 | 4.891 | 0.556 | 1.6968 / 55.5 | element 3 |
| 5 | 10.825 | d5 | air |  |
| 6 | 16.38 | 0.125 | 1.834 / 37.2 | element 4 |
| 7 | 1.876 | 0.537 | air |  |
| 8 | -2.246 | 0.102 | 1.71299 / 53.8 | element 5 |
| 9 | 2.247 | 0.397 | 1.84666 / 23.9 | element 6 |
| 10 | -18.91 | d10 | air |  |
| 11 | -3.676 | 0.136 | 1.71999 / 50.3 | element 7 |
| 12 | 4.372 | 0.295 | 1.80518 / 25.4 | element 8 |
| 13 | 63.754 | d13 | air |  |
| 14 | 7.323 | 0.636 | 1.60311 / 60.7 | element 9 |
| 15 | -3.863 | 0.113 | air |  |
| 16 | infinity | 0.227 | air | stop |
| 17 | 8.037 | 0.397 | 1.58913 / 61.2 | element 10 |
| 18 | -20.698 | 0.017 | air |  |
| 19 | 4.395 | 0.511 | 1.58913 / 61.2 | element 11 |
| 20 | -16.969 | 0.255 | air |  |
| 21 | -3.553 | 0.17 | 1.84666 / 23.9 | element 12 |
| 22 | 16.193 | 0.017 | air |  |
| 23 | 2.546 | 0.715 | 1.60311 / 60.7 | element 13 |
| 24 | -25.02 | 1.23 | air |  |
| 25 | -249.278 | 0.102 | 1.7495 / 35.3 | element 14 |
| 26 | 1.647 | 0.147 | air |  |
| 27 | 4.99 | 0.295 | 1.62299 / 58.1 | element 15 |
| 28 | -3.779 | 0.017 | air |  |
| 29 | 2.003 | 0.363 | 1.59551 / 39.2 | element 16 |
| 30 | 32.532 | 0.568 | air |  |
| 31 | infinity | 0.681 | 1.51633 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 9.38 | mm | 0.0375 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
