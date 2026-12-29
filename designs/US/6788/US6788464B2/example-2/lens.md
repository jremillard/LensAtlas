# Zoom lens, 16 elements, 29.01 to 101.49 mm, f/4.16 to 5.26

- lens: US6788464B2/example-2
- source: US6788464B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 101.49
- f_number: 4.16 to 5.26
- half_field_deg: 36.7 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 16 elements and one aspheric surface. The focal length is 29.01 to 101.49 mm at f/4.16
to 5.26, with a half field of 36.7 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 4.16 | 36.7 | 2.22 | 13.3 | 2.42 | 8.38 | 38.132132 |
| 2 | 48.5 | not given | not given | 11.42 | 7.55 | 5.69 | 5.11 | 48.188558 |
| 3 | 101.49 | 5.26 | 12.05 | 27.42 | 1.07 | 7.58 | 3.22 | 52.190636 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.043 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 54.731 | 7.8 | 1.622992 / 58.2 | element 2 |
| 3 | 1810.046 | 0.2 | air |  |
| 4 | 39.913 | 6.02 | 1.712995 / 53.9 | element 3 |
| 5 | 110.448 | d5 | air |  |
| 6 | 86.72 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 12.155 | 4.61 | air |  |
| 8 | -36.2 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 34.257 | 0.24 | air |  |
| 10 | 23.588 | 4.67 | 1.84666 / 23.8 | element 6 |
| 11 | -42.164 | 0.5 | air |  |
| 12 | -24.466 | 1 | 1.772499 / 49.6 | element 7 |
| 13 | -74.405 | d13 | air |  |
| 14 | infinity | 0.39 | air | stop |
| 15 | 27.66 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 14.694 | 3.45 | 1.603112 / 60.6 | element 9 |
| 17 | -37.267 | d17 | air |  |
| 18 | 22.808 | 3.13 | 1.517417 / 52.4 | element 10 |
| 19 | -24.447 | 1 | 1.834807 / 42.7 | element 11 |
| 20 | -1020.201 | 1.81 | air |  |
| 21 | -58.858 | 2.62 | 1.84666 / 23.8 | element 12 |
| 22 | -14.414 | 1 | 1.72342 / 38 | element 13 |
| 23 | 49.84 | d23 | air |  |
| 24 | 1498.357 | 3.72 | 1.583126 / 59.4 | element 14 |
| 25 | -27.41 | 0.16 | air | asphere |
| 26 | 57.947 | 5.67 | 1.517417 / 52.4 | element 15 |
| 27 | -23.52 | 1.73 | air |  |
| 28 | -19.69 | 1.4 | 1.805181 / 25.4 | element 16 |
| 29 | -142.394 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | 4.07453E-06 | -3.51279E-09 | 2.17623E-10 | -1.03456E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
