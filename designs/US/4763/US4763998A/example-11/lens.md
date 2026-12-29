# Zoom lens, 15 elements, 10.3 to 57 mm, f/1.2 to 1.7

- lens: US4763998A/example-11
- source: US4763998A
- example: Example 11, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.3 to 57
- f_number: 1.2 to 1.7
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 10.3 to 57 mm at f/1.2 to 1.7, with a half field of
28.5 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 1.2 | 28.5 | 1.365 | 23 | 16.688 | 4.497 | 3.413194 |
| 2 | 57 | 1.7 | not given | 21.085 | 3.28 | 2.39 | 18.795 | 3.408183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.46 | 2.25 | 1.80518 / 25.4 | element 1 |
| 2 | 41.36 | 8.8 | 1.60311 / 60.7 | element 2 |
| 3 | -85.05 | 0.15 | air |  |
| 4 | 30.41 | 3.8 | 1.62299 / 58.2 | element 3 |
| 5 | 60.91 | d5 | air |  |
| 6 | 203.44 | 1.1 | 1.6968 / 55.5 | element 4 |
| 7 | 18.43 | 4.3 | air |  |
| 8 | -21.78 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 21.78 | 3.2 | 1.84666 / 23.9 | element 6 |
| 10 | 184.02 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -474.39 | 3.3 | 1.7495 / 35.3 | element 7 |
| 13 | -33.26 | 0.15 | air |  |
| 14 | 39.4 | 6.2 | 1.62299 / 58.2 | element 8 |
| 15 | -23.23 | 1.18 | 1.84666 / 23.9 | element 9 |
| 16 | -52.34 | d16 | air |  |
| 17 | -24.76 | 1.2 | 1.5927 / 35.3 | element 10 |
| 18 | 308.42 | 0.24 | air |  |
| 19 | 275.06 | 3.4 | 1.744 / 44.7 | element 11 |
| 20 | -181.12 | 10 | air |  |
| 21 | -149.24 | 4.6 | 1.72 / 50.2 | element 12 |
| 22 | -28.86 | 0.15 | air |  |
| 23 | 73.25 | 1.3 | 1.84666 / 23.9 | element 13 |
| 24 | 19.7 | 2.95 | air |  |
| 25 | 65.08 | 3.85 | 1.64 / 60.1 | element 14 |
| 26 | -40.45 | 0.15 | air |  |
| 27 | 19.32 | 3.95 | 1.60311 / 60.7 | element 15 |
| 28 | 218.42 | 5 | air |  |
| 29 | infinity | 5.5 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 57 | mm | 0.228 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
