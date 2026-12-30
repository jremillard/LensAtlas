# Zoom lens, 10 elements, 5.944 to 16.941 mm, f/2.681 to 5.1

- lens: US7379250B2/example-1
- source: US7379250B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.944 to 16.941
- f_number: 2.681 to 5.1
- half_field_deg: 38.422 to 14.427
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
image-taking apparatus". It has 10 elements and 5 aspheric surfaces. The focal length is 5.944 to
16.941 mm at f/2.681 to 5.1, with a half field of 38.422 to 14.427 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.944 | 2.681 | 38.422 | 14.572 | 2.685 | 2.893 | 0.819789 |
| 2 | 10.046 | 3.779 | 23.7605 | 8.372 | 1.388 | 10.39 | 0.768923 |
| 3 | 16.941 | 5.1 | 14.4265 | 2.082 | 4.657 | 13.411 | 0.749048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 5.998 | 2.325 | air | asphere |
| 3 | infinity | 7.16 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 187.663 | 0.6 | 1.48749 / 70.45 | element 2 |
| 6 | 11.323 | 1.457 | 1.8061 / 33.27 | element 3 |
| 7 | 100.449 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 10.946 | 1.68 | 1.67003 / 47.19 | element 4 |
| 10 | -67.617 | 0.1 | air |  |
| 11 | 7.828 | 3.344 | 1.497 / 81.61 | element 5 |
| 12 | -28.442 | 0.786 | 1.84666 / 23.78 | element 6 |
| 13 | 11.474 | 1.536 | air |  |
| 14 | 27.094 | 1.2 | 1.53048 / 55.72 | element 7, asphere |
| 15 | 294.585 | d15 | air | asphere |
| 16 | 34.36 | 0.703 | 1.883 / 40.8 | element 8 |
| 17 | 5.622 | 1.964 | 1.71736 / 29.5 | element 9 |
| 18 | 17.636 | d18 | air |  |
| 19 | 48.043 | 2.522 | 1.53048 / 55.72 | element 10, asphere |
| 20 | -8.704 | 1.166 | air | asphere |
| 21 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | -1.68206E-09 | -1.56722E-10 |
| 14 | 0 | 9.13893E-04 | 3.1159E-05 | 3.6187E-06 | -2.64497E-07 | 0 |
| 15 | 0 | 2.09991E-03 | 4.51156E-05 | 7.89522E-06 | -4.36341E-07 | 0 |
| 19 | 0 | -7.33219E-04 | 2.72532E-05 | 0 | 0 | 0 |
| 20 | 0 | -9.57789E-05 | 2.61156E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.944 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.046 | mm | 0.0402 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.941 | mm | 0.0678 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- **Doubtful:** the text of the patent prints only A10 and A12 for surface 2; A4, A6 and A8 are
  missing there, although the other aspheric surfaces have them. With the printed terms the image of
  a point is 0.01 to 0.04 mm wide per mm of focal length. The table keeps the printed numbers.
