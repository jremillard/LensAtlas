# Zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1

- lens: US11768348B2/example-6
- source: US11768348B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 440
- f_number: 2.1 to 4.1
- half_field_deg: 26.57 to 0.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
23 elements with spherical surfaces only. The focal length is 11 to 440 mm at f/2.1 to 4.1, with a
half field of 26.57 to 0.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 11 | 2.1 | 26.57 | 0.7 | 0.5 | 135.73 | 10.01 |
| 2 | 70 | 2.09 | 4.49 | 94.66 | 6.33 | 24.21 | 21.74 |
| 3 | 440 | 4.1 | 0.72 | 124.33 | 9.6 | 11.22 | 1.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 409.19748 | 3 | 1.78 / 35 | element 1 |
| 2 | 146.05686 | 1.073 | air |  |
| 3 | 146.62324 | 13.58698 | 1.43875 / 94.93 | element 2 |
| 4 | -2000.89272 | 11.15 | air |  |
| 5 | 176.90502 | 7.31101 | 1.496999 / 81.54 | element 3 |
| 6 | 642.09606 | 0.2 | air |  |
| 7 | 164.00945 | 8.14483 | 1.496999 / 81.54 | element 4 |
| 8 | 760.50287 | 0.2 | air |  |
| 9 | 150.15352 | 6.60666 | 1.496999 / 81.54 | element 5 |
| 10 | 362.62493 | d10 | air |  |
| 11 | 212.43495 | 1 | 2.0033 / 28.27 | element 6 |
| 12 | 23.63162 | 7.54348 | air |  |
| 13 | -38.61056 | 0.9 | 1.816 / 46.62 | element 7 |
| 14 | 254.37113 | 0.7 | air |  |
| 15 | 66.58599 | 4.66748 | 1.92286 / 18.9 | element 8 |
| 16 | -63.93812 | d16 | air |  |
| 17 | -84.82044 | 1.1 | 1.816 / 46.62 | element 9 |
| 18 | -637.40158 | d18 | air |  |
| 19 | -46.25608 | 1.3 | 1.717004 / 47.92 | element 10 |
| 20 | 60.42386 | 3.40831 | 1.84649 / 23.9 | element 11 |
| 21 | 525.86703 | d21 | air |  |
| 22 | infinity | 3.96745 | air | stop |
| 23 | 226.67058 | 6.75742 | 1.607379 / 56.81 | element 12 |
| 24 | -52.36155 | 0.15 | air |  |
| 25 | 3180.72058 | 3.29188 | 1.518229 / 58.9 | element 13 |
| 26 | -125.09849 | 0.35 | air |  |
| 27 | 39.06865 | 9.43204 | 1.48749 / 70.23 | element 14 |
| 28 | -98.06367 | 1.5 | 1.834 / 37.17 | element 15 |
| 29 | -2415.03003 | 0.15 | air |  |
| 30 | 36.73108 | 8.3091 | 1.48749 / 70.23 | element 16 |
| 31 | -86.27365 | 1.5 | 1.882997 / 40.76 | element 17 |
| 32 | 30.30129 | 50 | air |  |
| 33 | -120.62916 | 4.64093 | 1.517417 / 52.43 | element 18 |
| 34 | -35.36457 | 2.54355 | air |  |
| 35 | 63.07563 | 1.2 | 1.785896 / 44.2 | element 19 |
| 36 | 31.79036 | 6.49533 | 1.517417 / 52.43 | element 20 |
| 37 | -109.65039 | 2.01 | air |  |
| 38 | 76.16107 | 5.44373 | 1.517417 / 52.43 | element 21 |
| 39 | -36.25647 | 1.2 | 1.834807 / 42.71 | element 22 |
| 40 | 48.07162 | 0.66799 | air |  |
| 41 | 33.72522 | 4.04093 | 1.48749 / 70.23 | element 23 |
| 42 | 1827.86184 | 3.8 | air |  |
| 43 | infinity | 34.375 | 1.60859 / 46.44 |  |
| 44 | infinity | 13.75 | 1.5168 / 64.17 |  |
| 45 | infinity | 9.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.5 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 440 | mm | 1.76 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.06 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.06 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.06 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `f_2` (calculated 69.17), `f_3` (calculated 416.9), `bf_2` (calculated 9.15),
  `bf_3` (calculated 13.35). The first group calculates to 162.51, the patent prints 161.84. No
  single misprint was found, and the long end depends strongly on it.
