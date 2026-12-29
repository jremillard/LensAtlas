# Zoom lens, 15 elements, 100 to 400 mm, f/5.6

- lens: US5448412A/example-5
- source: US5448412A
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 400
- f_number: 5.6
- half_field_deg: 12.5 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 15 elements with spherical surfaces only. The focal length is 100 to 400 mm at f/5.6, with a
half field of 12.5 to 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.5 | 2.12 | 56.7 | 18.77 | 73.228559 |
| 2 | 400 | 5.6 | 3 | 49.47 | 2.93 | 25.19 | 73.248882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.08 | 9 | 1.497 / 81.6 | element 1 |
| 2 | 958.2 | 0.8 | air |  |
| 3 | 48.825 | 6.86 | 1.48749 / 70.2 | element 2 |
| 4 | 57.041 | 3.2 | 1.7552 / 27.5 | element 3 |
| 5 | 44.602 | 20.77 | air |  |
| 6 | 90.766 | 10.2 | 1.48749 / 70.2 | element 4 |
| 7 | -164.417 | 3.3 | 1.72047 / 34.7 | element 5 |
| 8 | -578.755 | d8 | air |  |
| 9 | -286.64 | 1.8 | 1.7725 / 49.6 | element 6 |
| 10 | 60.883 | 3.8 | air |  |
| 11 | -69.086 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 32.632 | 4.3 | 1.84666 / 23.9 | element 8 |
| 13 | 170.112 | d13 | air |  |
| 14 | 106.87 | 5.8 | 1.48749 / 70.2 | element 9 |
| 15 | -38.112 | 2.2 | 1.8061 / 33.3 | element 10 |
| 16 | -63.106 | d16 | air |  |
| 17 | 43.544 | 4.7 | 1.48749 / 70.2 | element 11 |
| 18 | -278.882 | 2.2 | 1.76182 / 26.5 | element 12 |
| 19 | 349.224 | 47.1 | air |  |
| 20 | 63.953 | 3.3 | 1.56732 / 42.8 | element 13 |
| 21 | -311.082 | 2.69 | air |  |
| 22 | -42.664 | 1.9 | 1.7725 / 49.6 | element 14 |
| 23 | 48.917 | 4.9 | 1.58144 / 40.8 | element 15 |
| 24 | -110.707 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 73.23 | mm | 0.293 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.23 | mm | 0.293 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
