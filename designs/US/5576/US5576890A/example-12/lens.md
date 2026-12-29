# Zoom lens, 15 elements, 35.8 to 77.64 mm, f/2.9

- lens: US5576890A/example-12
- source: US5576890A
- example: Example 12, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.8 to 77.64
- f_number: 2.9
- half_field_deg: 31.15 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 35.8 to 77.64 mm at f/2.9, with a half field of 31.15 to 15.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.8 | 2.9 | 31.15 | 18.26 | 39.45 | 7.07 | 13.17 | 41.022938 |
| 2 | 54.93 | 2.9 | not given | 22.67 | 13.78 | 14.07 | 8.09 | 46.098111 |
| 3 | 77.64 | 2.9 | 15.6 | 17.75 | 2.44 | 21.07 | 3.01 | 51.161933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 791.76 | 2.62 | 1.80518 / 25.4 | element 1 |
| 2 | -1937.16 | 0.2 | air |  |
| 3 | 112.86 | 2.1 | 1.713 / 53.8 | element 2 |
| 4 | 51.4 | d4 | air |  |
| 5 | -317.21 | 2 | 1.7725 / 49.6 | element 3 |
| 6 | 44.52 | 0.6 | air |  |
| 7 | 43.29 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | 75.72 | d8 | air |  |
| 9 | 78.89 | 1.2 | 1.84666 / 23.8 | element 5 |
| 10 | 31.34 | 7.2 | 1.55963 / 61.2 | element 6 |
| 11 | -78204.1 | 0.15 | air |  |
| 12 | 52.3 | 6 | 1.6516 / 58.5 | element 7 |
| 13 | -104.66 | 0.15 | air |  |
| 14 | 43.06 | 3.3 | 1.6516 / 58.5 | element 8 |
| 15 | 95.4 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | -134.01 | 3 | 1.84666 / 23.8 | element 9 |
| 18 | -33.45 | 1.2 | 1.60311 / 60.7 | element 10 |
| 19 | 102.01 | 2 | air |  |
| 20 | -44.08 | 1.4 | 1.60311 / 60.7 | element 11 |
| 21 | 63.77 | d21 | air |  |
| 22 | 723.38 | 5.3 | 1.55963 / 61.2 | element 12 |
| 23 | -26.94 | 1.5 | 1.80518 / 25.4 | element 13 |
| 24 | -31.98 | 0.15 | air |  |
| 25 | 97.49 | 5 | 1.713 / 53.8 | element 14 |
| 26 | -48.3 | 2.5 | air |  |
| 27 | -32.1 | 1.35 | 1.84666 / 23.8 | element 15 |
| 28 | -125.97 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.8 | mm | 0.143 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 54.93 | mm | 0.22 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 77.64 | mm | 0.311 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
