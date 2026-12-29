# Zoom lens, 13 elements, 72.16 to 290 mm, f/4.1 to 5.7

- lens: US4836663A/example-1
- source: US4836663A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.16 to 290
- f_number: 4.1 to 5.7
- half_field_deg: 17.1 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 13 elements with spherical surfaces only. The focal length is 72.16 to 290 mm at f/4.1 to 5.7,
with a half field of 17.1 to 4.2 degrees. The table gives 3 positions.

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
| 1 | 72.16 | 4.1 | 17.1 | 3.35 | 29.81 | 30.06 | 53.083878 |
| 2 | 150 | 5.2 | 8.1 | 35.36 | 17 | 10.85 | 72.305479 |
| 3 | 290 | 5.7 | 4.2 | 58.71 | 3 | 1.5 | 81.661934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.27 | 4.9 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 110.72 | 7.93 | 1.497 / 81.6 | element 2 |
| 4 | -152.239 | 0.98 | air |  |
| 5 | -164.79 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | -1169.882 | d6 | air |  |
| 7 | 533 | 4.83 | 1.80518 / 25.4 | element 4 |
| 8 | -35.5 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 49.9 | 3.45 | air |  |
| 10 | -43.195 | 2.66 | 1.71736 / 29.5 | element 6 |
| 11 | -30.186 | 1.5 | 1.7725 / 49.6 | element 7 |
| 12 | 212.5 | d12 | air |  |
| 13 | 94.43 | 6.97 | 1.58913 / 61.2 | element 8 |
| 14 | -27.02 | 1.5 | 1.80518 / 25.4 | element 9 |
| 15 | -55.21 | d15 | air |  |
| 16 | 30.4 | 4.93 | 1.497 / 81.6 | element 10 |
| 17 | 166.61 | 26.61 | air |  |
| 18 | 47.79 | 4.3 | 1.5927 / 35.3 | element 11 |
| 19 | -96.9 | 1.89 | air |  |
| 20 | -31.885 | 1.5 | 1.834 / 37.2 | element 12 |
| 21 | 31.885 | 1.86 | air |  |
| 22 | 36.25 | 5.25 | 1.6727 / 32.1 | element 13 |
| 23 | -261.584 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.16 | mm | 0.289 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.08 | mm | 0.212 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.29 | mm | 0.289 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.64 | mm | 0.327 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is with the third lens group, which begins with surface 13, and
  that it is fixed.
