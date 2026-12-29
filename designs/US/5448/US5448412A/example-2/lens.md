# Zoom lens, 15 elements, 82 to 200 mm, f/2.8

- lens: US5448412A/example-2
- source: US5448412A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 200
- f_number: 2.8
- half_field_deg: 15.2 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 15 elements with spherical surfaces only. The focal length is 82 to 200 mm at f/2.8, with a half
field of 15.2 to 6.1 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.8 | 15.2 | 3.52 | 42.17 | 16.71 | 46.415992 |
| 2 | 200 | 2.8 | 6.1 | 47.58 | 2.78 | 12.04 | 46.421288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.166 | 9.2 | 1.497 / 81.6 | element 1 |
| 2 | 539.065 | 0.6 | air |  |
| 3 | 98.109 | 4 | 1.72825 / 28.5 | element 2 |
| 4 | 72.975 | 27 | air |  |
| 5 | 120.89 | 9 | 1.713 / 53.8 | element 3 |
| 6 | -260.958 | 3.3 | 1.80518 / 25.4 | element 4 |
| 7 | -4240.016 | d7 | air |  |
| 8 | -583.1 | 2 | 1.7725 / 49.6 | element 5 |
| 9 | 59.703 | 6 | air |  |
| 10 | -68.719 | 2 | 1.6968 / 55.5 | element 6 |
| 11 | 57.394 | 5.6 | 1.84666 / 23.8 | element 7 |
| 12 | -7258.267 | d12 | air |  |
| 13 | 364.441 | 4 | 1.6968 / 55.5 | element 8 |
| 14 | -138.922 | 0.3 | air |  |
| 15 | 449.689 | 7 | 1.6485 / 53 | element 9 |
| 16 | -48.81 | 2.2 | 1.72047 / 34.7 | element 10 |
| 17 | -309.014 | d17 | air |  |
| 18 | 54.738 | 5.7 | 1.497 / 81.6 | element 11 |
| 19 | -897.175 | 0.4 | air |  |
| 20 | 30.423 | 6.3 | 1.48749 / 70.2 | element 12 |
| 21 | 118.369 | 2.5 | 1.80518 / 25.4 | element 13 |
| 22 | 65.559 | 9.5 | air |  |
| 23 | 97.853 | 3.5 | 1.804 / 46.6 | element 14 |
| 24 | 23.714 | 36.5 | air |  |
| 25 | 56.123 | 6 | 1.48749 / 70.2 | element 15 |
| 26 | -166.084 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.42 | mm | 0.186 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.42 | mm | 0.186 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
