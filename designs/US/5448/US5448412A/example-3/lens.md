# Zoom lens, 15 elements, 100 to 400 mm, f/5.6

- lens: US5448412A/example-3
- source: US5448412A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 400
- f_number: 5.6
- half_field_deg: 12.6 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 15 elements with spherical surfaces only. The focal length is 100 to 400 mm at f/5.6, with a
half field of 12.6 to 3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.6 | 2.19 | 79.29 | 10.98 | 65.301562 |
| 2 | 400 | 5.6 | 3 | 43.59 | 3.34 | 45.53 | 65.337708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.904 | 6.6 | 1.48749 / 70.2 | element 1 |
| 2 | 318.452 | 0.8 | air |  |
| 3 | 71.844 | 9.6 | 1.48749 / 70.2 | element 2 |
| 4 | 214.556 | 0.8 | air |  |
| 5 | 84.735 | 3.8 | 1.68893 / 31.1 | element 3 |
| 6 | 54.895 | 19.82 | air |  |
| 7 | 95.033 | 10.9 | 1.48749 / 70.2 | element 4 |
| 8 | -116.643 | 3.3 | 1.60342 / 38 | element 5 |
| 9 | -500.224 | d9 | air |  |
| 10 | -474.527 | 1.8 | 1.7725 / 49.6 | element 6 |
| 11 | 51.878 | 4 | air |  |
| 12 | -53.307 | 2 | 1.6968 / 55.5 | element 7 |
| 13 | 55.43 | 4.2 | 1.84666 / 23.9 | element 8 |
| 14 | -453.287 | d14 | air |  |
| 15 | 102.639 | 6.1 | 1.48749 / 70.2 | element 9 |
| 16 | -41.72 | 2.2 | 1.72047 / 34.7 | element 10 |
| 17 | -77.12 | d17 | air |  |
| 18 | 51.93 | 4.4 | 1.48749 / 70.2 | element 11 |
| 19 | 510.371 | 2.2 | 1.76182 / 26.5 | element 12 |
| 20 | 161.105 | 63.53 | air |  |
| 21 | 74.719 | 3.2 | 1.60342 / 38 | element 13 |
| 22 | 351.079 | 4.38 | air |  |
| 23 | -38.483 | 1.8 | 1.7725 / 49.6 | element 14 |
| 24 | 95.009 | 0.2 | air |  |
| 25 | 72.034 | 5.6 | 1.53172 / 48.9 | element 15 |
| 26 | -53.11 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.3 | mm | 0.261 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.3 | mm | 0.261 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
