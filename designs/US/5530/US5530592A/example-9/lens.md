# Zoom lens, 14 elements, 1 to 12.65 mm, f/1.6 to 1.9

- lens: US5530592A/example-9
- source: US5530592A
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.65
- f_number: 1.6 to 1.9
- half_field_deg: 33.1 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 14
elements with spherical surfaces only. The focal length is 1 to 12.65 mm at f/1.6 to 1.9, with a
half field of 33.1 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 33.1 | 0.31 | 6.38 | 1.84 | 0.9714621 |
| 2 | 3.45 | not given | not given | 3.95 | 1.96 | 1.77 | 1.841634 |
| 3 | 12.65 | 1.9 | 2.95 | 6.37 | 0.33 | 1.84 | 0.9673651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.931 | 0.391 | 1.80518 / 25.4 | element 1 |
| 2 | 8.393 | 0.342 | air |  |
| 3 | 12.05 | 1.239 | 1.6968 / 55.5 | element 2 |
| 4 | -36.035 | 0.043 | air |  |
| 5 | 6.37 | 1.043 | 1.6968 / 55.5 | element 3 |
| 6 | 58.643 | d6 | air |  |
| 7 | 9.634 | 0.173 | 1.883 / 40.8 | element 4 |
| 8 | 1.857 | 0.844 | air |  |
| 9 | -3.185 | 0.152 | 1.6968 / 55.5 | element 5 |
| 10 | 3.14 | 0.217 | air |  |
| 11 | 3.696 | 0.5 | 1.84666 / 23.8 | element 6 |
| 12 | -21.979 | d12 | air |  |
| 13 | infinity | 0.326 | air | stop |
| 14 | -31.104 | 0.152 | 1.60311 / 60.7 | element 7 |
| 15 | 4.653 | 0.264 | air |  |
| 16 | -9.342 | 0.434 | 1.60342 / 38 | element 8 |
| 17 | -4.592 | 0.652 | air |  |
| 18 | 4.592 | 0.239 | 1.60342 / 38 | element 9 |
| 19 | -2.721 | 0.195 | 1.7859 / 44.2 | element 10 |
| 20 | -51.472 | d20 | air |  |
| 21 | 47.709 | 0.652 | 1.51633 / 64.2 | element 11 |
| 22 | -4.925 | 0.032 | air |  |
| 23 | 11.157 | 0.195 | 1.80518 / 25.4 | element 12 |
| 24 | 2.984 | 1.13 | 1.48749 / 70.2 | element 13 |
| 25 | -23.396 | 0.032 | air |  |
| 26 | 5.008 | 0.739 | 1.48749 / 70.2 | element 14 |
| 27 | -15.87 | 0.869 | air |  |
| 28 | infinity | 0.543 | 1.51633 / 64.2 |  |
| 29 | infinity | 4.347 | 1.60342 / 38 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 3.45 | mm | 0.0138 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 12.65 | mm | 0.0506 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.52144). The
  patent prints spaces for this position that do not give them.
