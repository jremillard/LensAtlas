# Zoom lens, 13 elements, 72.17 to 290 mm, f/4.1 to 5.8

- lens: US4836663A/example-3
- source: US4836663A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.17 to 290
- f_number: 4.1 to 5.8
- half_field_deg: 17 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 13 elements with spherical surfaces only. The focal length is 72.17 to 290 mm at f/4.1 to 5.8,
with a half field of 17 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 72.17 | 4.1 | 17 | 3 | 31.06 | 29.07 | 46.853638 |
| 2 | 150 | 5.2 | 8.1 | 35.08 | 17.76 | 10.29 | 65.623522 |
| 3 | 290 | 5.8 | 4.2 | 58.63 | 3 | 1.5 | 74.37019 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.791 | 4.9 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 108.03 | 7.93 | 1.497 / 81.6 | element 2 |
| 4 | -140.383 | 0.98 | air |  |
| 5 | -149.093 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | -705.598 | d6 | air |  |
| 7 | 491.235 | 4.83 | 1.80518 / 25.4 | element 4 |
| 8 | -35.704 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 50.638 | 3.45 | air |  |
| 10 | -44.613 | 2.66 | 1.71736 / 29.5 | element 6 |
| 11 | -32.826 | 1.5 | 1.7725 / 49.6 | element 7 |
| 12 | 194.756 | d12 | air |  |
| 13 | 82.598 | 6.97 | 1.58913 / 61.2 | element 8 |
| 14 | -27.135 | 1.5 | 1.80518 / 25.4 | element 9 |
| 15 | -58.329 | d15 | air |  |
| 16 | 36.264 | 4.48 | 1.51633 / 64.1 | element 10 |
| 17 | 332.029 | 31.85 | air |  |
| 18 | 47.892 | 4.3 | 1.57845 / 41.5 | element 11 |
| 19 | -97.482 | 1.64 | air |  |
| 20 | -34.935 | 1.5 | 1.7859 / 44.2 | element 12 |
| 21 | 30.574 | 1.74 | air |  |
| 22 | 33.154 | 5.18 | 1.60342 / 38 | element 13 |
| 23 | 1524.199 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.17 | mm | 0.289 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.88 | mm | 0.188 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.66 | mm | 0.263 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.45 | mm | 0.298 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is with the third lens group, which begins with surface 13, and
  that it is fixed.
