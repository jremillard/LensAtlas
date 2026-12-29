# Zoom lens, 21 elements, 72.5 to 194.99 mm, f/2.9

- lens: US6646804B2/example-1
- source: US6646804B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 194.99
- f_number: 2.9
- half_field_deg: 17.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 21 elements with spherical surfaces only. The focal length is 72.5 to 194.99 mm at
f/2.9, with a half field of 17.1 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d23 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.9 | 17.1 | 7.03 | 1.8 | 33.14 | 12.09 | 60.519267 |
| 2 | 99.5 | 2.9 | not given | 13.28 | 9.85 | 25.43 | 5.5 | 60.523196 |
| 3 | 194.99 | 2.9 | 6.2 | 34.81 | 17.55 | 0.7 | 1 | 60.532373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 419.962 | 2.8 | 1.7495 / 35.3 | element 1 |
| 2 | 132.534 | 0.23 | air |  |
| 3 | 138.957 | 7.52 | 1.497 / 81.5 | element 2 |
| 4 | -407.574 | 0.1 | air |  |
| 5 | 90.528 | 6.64 | 1.497 / 81.5 | element 3 |
| 6 | 332.596 | d6 | air |  |
| 7 | 47.719 | 2.5 | 1.84666 / 23.8 | element 4 |
| 8 | 41.657 | 1.82 | air |  |
| 9 | 49.949 | 8.77 | 1.48749 / 70.2 | element 5 |
| 10 | 6214.652 | d10 | air |  |
| 11 | 1840.842 | 1.4 | 1.8061 / 40.9 | element 6 |
| 12 | 36.505 | 5.55 | air |  |
| 13 | -86.16 | 1.4 | 1.48749 / 70.2 | element 7 |
| 14 | 38.587 | 5.08 | 1.84666 / 23.8 | element 8 |
| 15 | 422.938 | 2.47 | air |  |
| 16 | -67.77 | 1.4 | 1.71299 / 53.9 | element 9 |
| 17 | 304.729 | d17 | air |  |
| 18 | 218.633 | 7.01 | 1.497 / 81.5 | element 10 |
| 19 | -34.066 | 1.1 | air |  |
| 20 | -32.873 | 1.45 | 1.6668 / 33 | element 11 |
| 21 | -82.289 | 0.15 | air |  |
| 22 | 138.166 | 3 | 1.84666 / 23.8 | element 12 |
| 23 | infinity | d23 | air |  |
| 24 | infinity | 0.25 | air | stop |
| 25 | 53.68 | 5 | 1.7725 / 49.6 | element 13 |
| 26 | 138.666 | 7.32 | air |  |
| 27 | 44.371 | 3 | 1.84666 / 23.8 | element 14 |
| 28 | 23.175 | 0.15 | air |  |
| 29 | 23.436 | 7 | 1.60311 / 60.6 | element 15 |
| 30 | -203.339 | 2.99 | air |  |
| 31 | 269.475 | 3.5 | 1.84666 / 23.8 | element 16 |
| 32 | -82.499 | 1.35 | 1.6935 / 53.2 | element 17 |
| 33 | 31.261 | 3.9 | air |  |
| 34 | -66.833 | 1.35 | 1.6935 / 53.2 | element 18 |
| 35 | 136.353 | 4.79 | air |  |
| 36 | 113.45 | 8.89 | 1.497 / 81.5 | element 19 |
| 37 | -22.151 | 0.5 | air |  |
| 38 | -22.027 | 1.8 | 1.834 / 37.2 | element 20 |
| 39 | -49.895 | 4.22 | air |  |
| 40 | 117.787 | 4 | 1.834 / 37.2 | element 21 |
| 41 | -182.364 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 99.5 | mm | 0.398 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 194.99 | mm | 0.78 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
