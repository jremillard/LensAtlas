# Zoom lens, 20 elements, 81.6 to 392 mm, f/4.6 to 5.8

- lens: US9176307B2/example-1
- source: US9176307B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.6 to 5.8
- half_field_deg: 15.15 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 20 elements with spherical surfaces only. The focal
length is 81.6 to 392 mm at f/4.6 to 5.8, with a half field of 15.15 to 3.1 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.6 | 15.15 | 2.3136 | 74.5443 | 15.6961 | 25.6497 | 59.571645 |
| 2 | 200 | 4.9 | 6.05 | 25.2531 | 34.7297 | 31.1663 | 10.4793 | 76.304606 |
| 3 | 392 | 5.8 | 3.1 | 34.1938 | 2 | 29.4377 | 2 | 110.798758 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.3626 | 3.3 | 1.79952 / 42.1 | element 1 |
| 2 | 64.4126 | 13.7 | 1.49782 / 82.6 | element 2 |
| 3 | -323.4131 | 0.2 | air |  |
| 4 | 90.0991 | 3 | 1.84666 / 23.8 | element 3 |
| 5 | 66.7633 | 6.9 | 1.59319 / 67.9 | element 4 |
| 6 | 221.4083 | d6 | air |  |
| 7 | 289.4442 | 2 | 1.7725 / 49.6 | element 5 |
| 8 | 54.542 | 4.4 | air |  |
| 9 | -85.1025 | 2 | 1.755 / 52.3 | element 6 |
| 10 | 56.3666 | 5.6 | 1.80809 / 22.7 | element 7 |
| 11 | -157.5631 | 1.9 | air |  |
| 12 | -63.3615 | 2 | 1.816 / 46.6 | element 8 |
| 13 | -303.6297 | d13 | air |  |
| 14 | 136.055 | 4.7 | 1.72 / 43.6 | element 9 |
| 15 | -119.9075 | 0.2 | air |  |
| 16 | 128.5528 | 7 | 1.603 / 65.4 | element 10 |
| 17 | -76.6023 | 2 | 1.84666 / 23.8 | element 11 |
| 18 | -1425.8055 | 0.4 | air |  |
| 19 | 53.8121 | 5 | 1.59319 / 67.9 | element 12 |
| 20 | 43.592 | d20 | air |  |
| 21 | 90.8618 | 2 | 1.834 / 37.2 | element 13 |
| 22 | 94.8728 | 2.6 | air |  |
| 23 | -116.9535 | 1.8 | 1.7725 / 49.6 | element 14 |
| 24 | 287.3742 | 3.5 | 1.84666 / 23.8 | element 15 |
| 25 | 844.7596 | 3.3 | air |  |
| 26 | infinity | d26 | air | stop |
| 27 | 33.3813 | 4.9 | 1.804 / 46.6 | element 16 |
| 28 | 70.0018 | 13.3 | air |  |
| 29 | 65.7975 | 1.3 | 1.68893 / 31.2 | element 17 |
| 30 | 18.9846 | 14 | 1.48749 / 70.3 | element 18 |
| 31 | -54.3746 | 5.2 | air |  |
| 32 | -30.2199 | 1.5 | 1.816 / 46.6 | element 19 |
| 33 | 39.6615 | 4.5 | 1.80518 / 25.5 | element 20 |
| 34 | -96.7465 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.4758 | mm | 0.238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.051 | mm | 0.304 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 110.0483 | mm | 0.44 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 110.799). The
  patent means something else, or the number was misread.
