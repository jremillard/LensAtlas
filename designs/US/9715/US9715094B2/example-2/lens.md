# Zoom lens, 13 elements, 18.6 to 44.95 mm, f/3.59 to 5.88

- lens: US9715094B2/example-2
- source: US9715094B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 44.95
- f_number: 3.59 to 5.88
- half_field_deg: 36.29 to 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 18.6 to 44.95 mm at
f/3.59 to 5.88, with a half field of 36.29 to 16.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.59 | 36.29 | 20.69 | 1.82 | 3.36 | 3.4 | 35.537808 |
| 2 | 24 | 4.02 | 29.65 | 12.99 | 2.36 | 2.82 | 2.75 | 41.912268 |
| 3 | 44.95 | 5.88 | 16.9 | 1.59 | 3.65 | 1.54 | 1.3 | 66.630111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.472 | 4.77 | 1.60311 / 60.6 | element 1 |
| 2 | 285.137 | 0.9 | air |  |
| 3 | 32.155 | 1.45 | 1.83481 / 42.7 | element 2 |
| 4 | 16.775 | 8 | air |  |
| 5 | -81.988 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 20.229 | 4.57 | air |  |
| 7 | 25.856 | 4.72 | 1.80518 / 25.4 | element 4 |
| 8 | 1057.92 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 60.963 | d9 | air |  |
| 10 | 84.795 | 2.04 | 1.60311 / 60.6 | element 6 |
| 11 | -29.075 | d11 | air |  |
| 12 | -28.863 | 0.7 | 1.834 / 37.2 | element 7 |
| 13 | 140.037 | d13 | air |  |
| 14 | 26.627 | 2.86 | 1.63854 / 55.4 | element 8 |
| 15 | -88.843 | 1.26 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 22.681 | 3.77 | 1.60311 / 60.6 | element 9 |
| 18 | -42.787 | 0.75 | 1.85026 / 32.3 | element 10 |
| 19 | -442.053 | 2.83 | air |  |
| 20 | -34.449 | 0.7 | 1.7495 / 35.3 | element 11 |
| 21 | 22.95 | 1.71 | 1.84666 / 23.8 | element 12 |
| 22 | 32.982 | d22 | air |  |
| 23 | 125.415 | 3.41 | 1.58313 / 59.4 | element 13, asphere |
| 24 | -21.604 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 23 | 0 | -4.18951E-05 | 1.10198E-08 | -3.16464E-09 | 8.52289E-11 | -7.29854E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.55 | mm | 0.142 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.93 | mm | 0.168 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.95 | mm | 0.18 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.7 | mm | 0.267 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
