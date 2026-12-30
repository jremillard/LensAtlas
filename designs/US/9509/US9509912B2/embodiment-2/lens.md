# Zoom lens, 15 elements, 56.53 to 241.99 mm, f/4.16 to 5.88

- lens: US9509912B2/embodiment-2
- source: US9509912B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.53 to 241.99
- f_number: 4.16 to 5.88
- half_field_deg: 13.58 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 56.53 to
241.99 mm at f/4.16 to 5.88, with a half field of 13.58 to 3.24 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 56.53 | 4.16 | 13.58 | 7 | 28.48 | 18.2 | 2 | 4.77 |
| 2 | 133 | 5.15 | 6.86 | 39 | 12.29 | 10.96 | 4.77 | 25.43 |
| 3 | 241.99 | 5.88 | 3.24 | 57 | 1 | 12.42 | 3.67 | 36.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.406 | 3.78 | 1.48749 / 70.2 | element 1 |
| 2 | -1441.511 | 0.15 | air |  |
| 3 | 102.85 | 1.5 | 1.65412 / 39.7 | element 2 |
| 4 | 43.321 | 5.16 | 1.497 / 81.5 | element 3 |
| 5 | 434.728 | d5 | air |  |
| 6 | -390.425 | 1 | 1.72916 / 54.7 | element 4 |
| 7 | 20.102 | 3.19 | 1.84666 / 23.8 | element 5 |
| 8 | 48.621 | 1.97 | air |  |
| 9 | -44.138 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 243.626 | d10 | air |  |
| 11 | 59.668 | 3.09 | 1.72916 / 54.7 | element 7 |
| 12 | -57.807 | 5.02 | air |  |
| 13 | 31.185 | 3.91 | 1.48749 / 70.2 | element 8 |
| 14 | -37.629 | 1 | 1.90366 / 31.3 | element 9 |
| 15 | 107.506 | 5.12 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -402.067 | 1 | 1.7495 / 35.3 | element 10 |
| 18 | 38.772 | 0.67 | air |  |
| 19 | 87.555 | 3.7 | 1.60311 / 60.6 | element 11 |
| 20 | -36.374 | 1.47 | air |  |
| 21 | 25.406 | 2.22 | 1.54072 / 47.2 | element 12 |
| 22 | 89.105 | d22 | air |  |
| 23 | -42.175 | 1.3 | 1.80518 / 25.4 | element 13 |
| 24 | -29.178 | 4.27 | air |  |
| 25 | -26.375 | 0.7 | 1.51823 / 58.9 | element 14 |
| 26 | 40.439 | d26 | air |  |
| 27 | 80.255 | 1.66 | 1.68893 / 31.1 | element 15 |
| 28 | 210.811 | 37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.53 | mm | 0.226 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 133 | mm | 0.532 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 241.99 | mm | 0.968 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `f_3` (calculated 246.985), `bf_1` (calculated 37.2652).
- The first lens group (surfaces 1 to 5) calculates to a focal length of 126.54, the patent prints
  125.15. One of its numbers is probably misprinted, and which one is not known. So the focal
  lengths and image distances at positions 2 and 3 are off.
- Half field at position 2: the patent prints 6.86. The image height of 13.66 gives 5.86, so it is
  probably a misprint.
