# Zoom lens, 12 elements, 72.17 to 290 mm, f/4.1 to 5.7

- lens: US4836663A/example-2
- source: US4836663A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.17 to 290
- f_number: 4.1 to 5.7
- half_field_deg: 17 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 12 elements with spherical surfaces only. The focal length is 72.17 to 290 mm at f/4.1 to 5.7,
with a half field of 17 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 72.17 | 4.1 | 17 | 5 | 30.38 | 29.1 | 47.007469 |
| 2 | 150 | 5.2 | 8.1 | 36.83 | 17.45 | 10.2 | 65.915583 |
| 3 | 290 | 5.7 | 4.2 | 59.83 | 3.15 | 1.5 | 74.606808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.246 | 7.13 | 1.48749 / 70.2 | element 1 |
| 2 | -492.643 | 0.1 | air |  |
| 3 | 213.24 | 7.8 | 1.48749 / 70.2 | element 2 |
| 4 | -117.139 | 2.5 | 1.80518 / 25.4 | element 3 |
| 5 | -376.476 | d5 | air |  |
| 6 | 292.03 | 4.83 | 1.80518 / 25.4 | element 4 |
| 7 | -31.295 | 1.5 | 1.6968 / 55.5 | element 5 |
| 8 | 49.405 | 3.45 | air |  |
| 9 | -39.756 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 153.755 | d10 | air |  |
| 11 | 87.646 | 6.97 | 1.58913 / 61.2 | element 7 |
| 12 | -25.54 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -51.674 | d13 | air |  |
| 14 | 32.616 | 4.93 | 1.48749 / 70.2 | element 9 |
| 15 | 176.72 | 30.92 | air |  |
| 16 | 52.011 | 4.28 | 1.5927 / 35.3 | element 10 |
| 17 | -88.688 | 1.76 | air |  |
| 18 | -32.072 | 1.5 | 1.834 / 37.2 | element 11 |
| 19 | 35.865 | 1.76 | air |  |
| 20 | 39.037 | 5.28 | 1.6727 / 32.1 | element 12 |
| 21 | -230.058 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.17 | mm | 0.289 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47 | mm | 0.188 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.9 | mm | 0.264 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.6 | mm | 0.298 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is with the third lens group, which begins with surface 11, and
  that it is fixed.
