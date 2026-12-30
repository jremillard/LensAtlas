# Zoom lens, 9 elements, 6.72 to 33.14 mm, f/3.56 to 5

- lens: US7450314B2/example-8
- source: US7450314B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.72 to 33.14
- f_number: 3.56 to 5
- half_field_deg: 29.64 to 6.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.72 to 33.14 mm at
f/3.56 to 5, with a half field of 29.64 to 6.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.72 | 3.56 | 29.64 | 0.5 | 11.05 | 2.45 | 2.1 | 4.5 |
| 2 | 14.95 | 4.56 | 13.8 | 4.54 | 5.13 | 2.01 | 7.43 | 4.78 |
| 3 | 33.14 | 5 | 6.355 | 9.73 | 0.7 | 0.7 | 11.81 | 2.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.033 | 0.8 | 1.68893 / 31.16 | element 1 |
| 2 | 11.916 | 4.87 | 1.497 / 81.54 | element 2 |
| 3 | -24.715 | d3 | air | asphere |
| 4 | -23.678 | 0.9 | 1.8061 / 40.92 | element 3 |
| 5 | 4.332 | 1.44 | air | asphere |
| 6 | 7.263 | 2.15 | 1.92286 / 18.9 | element 4 |
| 7 | 14.483 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 7.741 | 2.7 | 1.7353 / 45.54 | element 5, asphere |
| 10 | -4.396 | 0.7 | 1.70238 / 31.3 | element 6 |
| 11 | 78.48 | d11 | air | asphere |
| 12 | 16.698 | 1.4 | 1.714 / 46.56 | element 7 |
| 13 | -12.452 | 0.2 | air |  |
| 14 | 17.167 | 0.5 | 1.90366 / 31.31 | element 8 |
| 15 | 4.913 | d15 | air |  |
| 16 | 15.196 | 1.5 | 1.71391 / 47.42 | element 9, asphere |
| 17 | -94.286 | d17 | air |  |
| 18 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -11.239 | -2.47152E-06 | 3.12834E-07 | -5.41204E-09 | 3.70244E-11 |
| 5 | -0.768 | 1.1979E-04 | 6.25969E-06 | -9.37257E-07 | 2.06363E-08 |
| 9 | -0.006 | 1.44294E-04 | -2.03803E-06 | 2.01781E-06 | -3.1509E-07 |
| 11 | -21.383 | 1.34959E-03 | 3.07904E-05 | 0 | 0 |
| 16 | -31.633 | 1.06613E-03 | -2.412E-05 | 3.76819E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.72 | mm | 0.0269 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 14.95 | mm | 0.0598 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 33.14 | mm | 0.133 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
