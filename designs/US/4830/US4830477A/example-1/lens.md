# Zoom lens, 17 elements, 71.5 to 246 mm, f/4

- lens: US4830477A/example-1
- source: US4830477A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 71.5 to 246
- f_number: 4
- half_field_deg: 18.85 to 5.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens capable of obtaining focal lengths
beyond a variable focal length range". It has 17 elements with spherical surfaces only. The focal
length is 71.5 to 246 mm at f/4, with a half field of 18.85 to 5.05 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.5 | 4 | 18.85 | 0.496 | 45.511 | 7 | 26.311 | 4 | 32.554638 |
| 2 | 140 | 4 | not given | 26.42 | 22.906 | 3.682 | 26.311 | 4 | 32.570382 |
| 3 | 205 | 4 | not given | 34.999 | 1.456 | 16.552 | 26.311 | 4 | 32.590293 |
| 4 | 246 | 4 | 5.05 | 34.999 | 1.456 | 2.275 | 18.811 | 25.778 | 32.588176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.51 | 2.7 | 1.76182 / 26.6 | element 1 |
| 2 | 70.06 | 0.1 | air |  |
| 3 | 71.1 | 7 | 1.43387 / 95.1 | element 2 |
| 4 | -1092.86 | 0.1 | air |  |
| 5 | 64.71 | 6 | 1.48749 / 70.1 | element 3 |
| 6 | -1456.43 | d6 | air |  |
| 7 | 712.07 | 2.19 | 1.816 / 46.6 | element 4 |
| 8 | 50.43 | 4.3 | air |  |
| 9 | -45.41 | 2.09 | 1.7865 / 50 | element 5 |
| 10 | 47.68 | 4.23 | 1.84666 / 23.9 | element 6 |
| 11 | -265.7 | d11 | air |  |
| 12 | 97.53 | 6 | 1.51742 / 52.4 | element 7 |
| 13 | -35.61 | 1.5 | 1.69895 / 30.1 | element 8 |
| 14 | -80.27 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 119.52 | 3.5 | 1.5927 / 35.3 | element 9 |
| 17 | -14115.43 | 0.15 | air |  |
| 18 | 68.95 | 3.5 | 1.56444 / 43.8 | element 10 |
| 19 | 120.41 | 0.15 | air |  |
| 20 | 37.32 | 10.04 | 1.51118 / 51 | element 11 |
| 21 | -250.17 | 9.78 | 1.84666 / 23.9 | element 12 |
| 22 | 32.53 | 5.07 | air |  |
| 23 | 109.28 | 3 | 1.69895 / 30.1 | element 13 |
| 24 | -71.94 | d24 | air |  |
| 25 | -50.85 | 3.5 | 1.834 / 37.2 | element 14 |
| 26 | -22.16 | 1 | 1.7725 / 49.6 | element 15 |
| 27 | 1071.61 | d27 | air |  |
| 28 | -24.94 | 1.83 | 1.816 / 46.6 | element 16 |
| 29 | -55.23 | 0.15 | air |  |
| 30 | 342.35 | 5 | 1.51118 / 51 | element 17 |
| 31 | -33.51 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 205 | mm | 0.82 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 246 | mm | 0.984 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
