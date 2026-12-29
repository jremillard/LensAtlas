# Zoom lens, 9 elements, 4.375 to 12.649 mm, f/2.83 to 4.62

- lens: US6819499B2/example-2
- source: US6819499B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.375 to 12.649
- f_number: 2.83 to 4.62
- half_field_deg: 37.8 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system, and image pickup system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 4.375 to 12.649 mm at
f/2.83 to 4.62, with a half field of 37.8 to 15.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 4.375 | 2.83 | 37.8 | 16.57 | 0.5 |
| 2 | 7.411 | 3.48 | 24.1 | 6.83 | 5.03 |
| 3 | 12.649 | 4.62 | 15.8 | 1 | 12.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.773 | 1.1 | 1.6968 / 55.53 | element 1 |
| 2 | 9.476 | 1.53 | air |  |
| 3 | 14.021 | 1 | 1.6968 / 55.53 | element 2 |
| 4 | 8.058 | 2.59 | air |  |
| 5 | 40.949 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 7.484 | 2.33 | air | asphere |
| 7 | 14.074 | 2.21 | 1.80518 / 25.42 | element 4 |
| 8 | 315.362 | d8 | air |  |
| 9 | infinity | 0.87 | air | stop |
| 10 | 8.943 | 2.8 | 1.60311 / 60.64 | element 5, asphere |
| 11 | -19.486 | 1.74 | air |  |
| 12 | 11.249 | 3.34 | 1.61272 / 58.72 | element 6 |
| 13 | -8.479 | 0.5 | 1.74077 / 27.79 | element 7 |
| 14 | 5.482 | 3.17 | air |  |
| 15 | 15.126 | 2.29 | 1.60342 / 38.03 | element 8 |
| 16 | -48.736 | d16 | air |  |
| 17 | 12.445 | 1.39 | 1.56384 / 60.67 | element 9, asphere |
| 18 | -250.472 | 4.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.68865E-04 | -1.90729E-06 | -9.53501E-08 | 8.24639E-12 |
| 10 | 0 | -2.77414E-04 | 2.77354E-06 | -4.45517E-07 | 1.14044E-08 |
| 17 | 0 | -2.92081E-04 | 1.48703E-05 | -6.56437E-07 | 1.022E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.375 | mm | 0.0175 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.411 | mm | 0.0296 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.649 | mm | 0.0506 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
