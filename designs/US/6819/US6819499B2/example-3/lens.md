# Zoom lens, 8 elements, 4.374 to 12.649 mm, f/2.31 to 4

- lens: US6819499B2/example-3
- source: US6819499B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.374 to 12.649
- f_number: 2.31 to 4
- half_field_deg: 37.9 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system, and image pickup system using
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 4.374 to 12.649 mm at
f/2.31 to 4, with a half field of 37.9 to 15.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 4.374 | 2.31 | 37.9 | 15.02 | 1 |
| 2 | 7.448 | 2.93 | 24 | 6.19 | 5.8 |
| 3 | 12.649 | 4 | 15.8 | 1 | 13.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.947 | 0.95 | 1.6968 / 55.53 | element 1 |
| 2 | 6.794 | 3.43 | air |  |
| 3 | 25.746 | 0.7 | 1.7859 / 44.2 | element 2 |
| 4 | 6.745 | 2.48 | air | asphere |
| 5 | 13.847 | 2.1 | 1.80518 / 25.42 | element 3 |
| 6 | 102.749 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 8.691 | 3.92 | 1.60311 / 60.64 | element 4, asphere |
| 9 | -18.462 | 0.5 | air |  |
| 10 | 9.505 | 3.45 | 1.61272 / 58.72 | element 5 |
| 11 | -10.051 | 0.5 | 1.74077 / 27.79 | element 6 |
| 12 | 4.905 | 3.42 | air |  |
| 13 | 15.706 | 1.01 | 1.60342 / 38.03 | element 7 |
| 14 | 17250.422 | d14 | air |  |
| 15 | 11.303 | 1.78 | 1.56384 / 60.67 | element 8, asphere |
| 16 | -48.249 | 3.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.75781E-04 | -2.01153E-06 | -2.60007E-07 | -3.72946E-10 |
| 8 | 0 | -2.80524E-04 | -1.61468E-06 | -1.94898E-08 | -1.27601E-10 |
| 15 | 0 | -2.70433E-04 | 1.36913E-05 | -6.86548E-07 | 1.27612E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.374 | mm | 0.0175 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.448 | mm | 0.0298 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.649 | mm | 0.0506 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
