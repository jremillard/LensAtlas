# Zoom lens, 14 elements, 100.05 to 400 mm, f/5.6 to 5.9

- lens: US5448412A/example-6
- source: US5448412A
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100.05 to 400
- f_number: 5.6 to 5.9
- half_field_deg: 12.5 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 14 elements with spherical surfaces only. The focal length is 100.05 to 400 mm at f/5.6 to 5.9,
with a half field of 12.5 to 3.1 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d25 |
|---|---|---|---|---|---|---|
| 1 | 100.05 | 5.6 | 12.5 | 3.33 | 77.09 | 46.897164 |
| 2 | 400 | 5.9 | 3.1 | 28.98 | 3.46 | 94.864129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91 | 8 | 1.48749 / 70.2 | element 1 |
| 2 | 251.125 | 1.8 | air |  |
| 3 | 109.005 | 6.4 | 1.497 / 81.6 | element 2 |
| 4 | 236.662 | 1.8 | air |  |
| 5 | 68.537 | 4 | 1.80518 / 25.4 | element 3 |
| 6 | 54.198 | 20.25 | air |  |
| 7 | 96.607 | 9.8 | 1.48749 / 70.2 | element 4 |
| 8 | -161.961 | 3.3 | 1.69895 / 30.1 | element 5 |
| 9 | -543.851 | d9 | air |  |
| 10 | 211.702 | 1.8 | 1.72916 / 54.7 | element 6 |
| 11 | 48.606 | 6.4 | air |  |
| 12 | -53.796 | 2 | 1.6968 / 55.5 | element 7 |
| 13 | 51.158 | 5.2 | 1.84666 / 23.8 | element 8 |
| 14 | 513.925 | d14 | air |  |
| 15 | 72.961 | 5.3 | 1.55963 / 61.2 | element 9 |
| 16 | -197.55 | 0.1 | air |  |
| 17 | 58.433 | 7 | 1.51633 / 64.1 | element 10 |
| 18 | -85.532 | 2.2 | 1.80518 / 25.4 | element 11 |
| 19 | 532.841 | 57.42 | air |  |
| 20 | 62.071 | 4.2 | 1.56732 / 42.8 | element 12 |
| 21 | -132.498 | 2.96 | air |  |
| 22 | -42.229 | 2 | 1.7725 / 49.6 | element 13 |
| 23 | 47.953 | 0.5 | air |  |
| 24 | 42.779 | 4.5 | 1.61293 / 37 | element 14 |
| 25 | 4924.7 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.05 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.9 | mm | 0.188 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 94.88 | mm | 0.38 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
