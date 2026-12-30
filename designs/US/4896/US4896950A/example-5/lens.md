# Zoom lens, 20 elements, 35.9 mm, f/4 to 5.6

- lens: US4896950A/example-5
- source: US4896950A
- example: Example 5, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 20 elements with spherical surfaces only. The focal length is 35.9 mm at f/4 to 5.6, with a half
field of 31 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d27 | d30 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 4 | 31 | 3.12 | 48.27 | 17.2 | 5.79 | 41.5 | 46.512403 |
| 2 | not given | not given | not given | 33.06 | 23.5 | 8.2 | 43.81 | 37.06 | 46.543434 |
| 3 | not given | 5.6 | 3.6 | 62.99 | 4.27 | 4.1 | 81.84 | 22.19 | 46.489006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.19 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 78.12 | 9 | 1.43387 / 95.1 | element 2 |
| 3 | -373.42 | 0.1 | air |  |
| 4 | 64.29 | 5.5 | 1.49782 / 66.3 | element 3 |
| 5 | 166.17 | d5 | air |  |
| 6 | 126.27 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 24.49 | 8.7 | air |  |
| 8 | -67.3 | 2.5 | 1.84666 / 23.9 | element 5 |
| 9 | -52 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 140.3 | 1 | air |  |
| 11 | 49.94 | 6.5 | 1.84666 / 23.9 | element 7 |
| 12 | -51.67 | 1.5 | air |  |
| 13 | -39.11 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 355.48 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 132.71 | 4 | 1.51633 / 64.1 | element 9 |
| 17 | -129.59 | 0.11 | air |  |
| 18 | 70.7 | 4.21 | 1.51633 / 64.1 | element 10 |
| 19 | 47461.89 | 0.11 | air |  |
| 20 | 50.35 | 5.26 | 1.51633 / 64.1 | element 11 |
| 21 | 141.76 | 1.03 | air |  |
| 22 | 139.5 | 4.13 | 1.84666 / 23.9 | element 12 |
| 23 | 39.61 | 3.1 | air |  |
| 24 | 173.01 | 4.13 | 1.51118 / 51 | element 13 |
| 25 | -122.88 | 0.1 | air |  |
| 26 | 84.41 | 4.13 | 1.51118 / 51 | element 14 |
| 27 | -746.49 | d27 | air |  |
| 28 | -88.41 | 2.98 | 1.883 / 40.8 | element 15 |
| 29 | 100 | 3.86 | 1.80518 / 25.4 | element 16 |
| 30 | -345.13 | d30 | air |  |
| 31 | 1472.04 | 6 | 1.51633 / 64.1 | element 17 |
| 32 | -40.27 | 0.1 | air |  |
| 33 | 93.85 | 5 | 1.51118 / 51 | element 18 |
| 34 | -137.58 | 2.94 | air |  |
| 35 | -43.03 | 2 | 1.8061 / 40.9 | element 19 |
| 36 | 75.27 | 0.5 | air |  |
| 37 | 124.66 | 5 | 1.51118 / 51 | element 20 |
| 38 | -71.07 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length only for position 1. The calculated ones of the other positions
  are in the last place of a zoom from 36 to about 342 mm; the paraxial focus stays within 0.03 mm
  at all three positions, as it should.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
