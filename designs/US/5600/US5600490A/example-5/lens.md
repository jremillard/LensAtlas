# Zoom projection lens, 13 elements, 159.65 to 319.29 mm, f/4.4 to 5.1

- lens: US5600490A/example-5
- source: US5600490A
- example: Example 5, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 159.65 to 319.29
- f_number: 4.4 to 5.1
- half_field_deg: 17.3 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 13 elements with spherical surfaces only. The focal length is 159.65 to 319.29 mm at
f/4.4 to 5.1, with a half field of 17.3 to 8.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 159.65 | 4.4 | 17.3 | 9.32 | 58.28 | 0 | 15.097755 |
| 2 | 223.5 | not given | not given | 19.9 | 32.75 | 14.95 | 15.099154 |
| 3 | 319.29 | 5.1 | 8.9 | 27.89 | 2.61 | 37.1 | 15.093422 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.617 | 3.8 | 1.80518 / 25.4 | element 1 |
| 2 | 54.046 | 11.41 | 1.62299 / 58.2 | element 2 |
| 3 | 283.981 | 0.2 | air |  |
| 4 | 168.453 | 4.9 | 1.6968 / 55.5 | element 3 |
| 5 | 1159.321 | d5 | air |  |
| 6 | -249.459 | 2.5 | 1.51742 / 52.4 | element 4 |
| 7 | 50.468 | 9.64 | air |  |
| 8 | -117.377 | 2.3 | 1.70154 / 41.2 | element 5 |
| 9 | 47.474 | 7.08 | 1.84666 / 23.8 | element 6 |
| 10 | 125.548 | 4 | air |  |
| 11 | 149.451 | 4 | 1.84666 / 23.8 | element 7 |
| 12 | 763.468 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 147.072 | 9.58 | 1.713 / 53.8 | element 8 |
| 15 | -81.613 | 0.59 | air |  |
| 16 | -72.946 | 2.91 | 1.51742 / 52.4 | element 9 |
| 17 | -229.214 | 13.07 | air |  |
| 18 | -137.061 | 3.16 | 1.69895 / 30.1 | element 10 |
| 19 | 127.637 | 1.09 | air |  |
| 20 | 180.635 | 8.94 | 1.618 / 63.4 | element 11 |
| 21 | -113.258 | 0.2 | air |  |
| 22 | 464.756 | 3.92 | 1.6968 / 55.5 | element 12 |
| 23 | -1255.577 | d23 | air |  |
| 24 | infinity | 201.5 | air |  |
| 25 | 140 | 13.5 | 1.51633 / 64.2 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 159.65 | mm | 0.639 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 223.5 | mm | 0.894 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 319.29 | mm | 1.28 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
