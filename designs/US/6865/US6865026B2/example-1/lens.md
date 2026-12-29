# Zoom lens, 5 elements, 5.953 to 12.014 mm, f/2.88 to 4.5

- lens: US6865026B2/example-1
- source: US6865026B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.953 to 12.014
- f_number: 2.88 to 4.5
- half_field_deg: 30.8 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 5 elements and 5 aspheric surfaces. The focal length is 5.953 to 12.014 mm at
f/2.88 to 4.5, with a half field of 30.8 to 16.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.953 | 2.88 | 30.8 | 9.19 | 1 | 0.83 |
| 2 | 8.441 | 3.66 | 22.6 | 5.25 | 5.52 | 0.24 |
| 3 | 12.014 | 4.5 | 16.3 | 0.71 | 10.02 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.745 | 1 | 1.497 / 81.54 | element 1 |
| 2 | 9.526 | 2.15 | air | asphere |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 15.276 | 1.46 | 1.84666 / 23.78 | element 2 |
| 6 | 16.094 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.164 | 4.57 | 1.72916 / 54.68 | element 3, asphere |
| 9 | -6.072 | 0.1 | air |  |
| 10 | -45.541 | 2.87 | 1.6727 / 32.1 | element 4, asphere |
| 11 | 3.363 | d11 | air | asphere |
| 12 | 13.441 | 4.77 | 1.48749 / 70.23 | element 5 |
| 13 | -6.927 | d13 | air | asphere |
| 14 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.4702E-04 | -1.59222E-06 | -6.66878E-09 |
| 8 | 0 | -6.94821E-04 | -2.86561E-05 | -4.95151E-06 |
| 10 | 0 | -3.19713E-03 | 8.56764E-05 | 5.81075E-06 |
| 11 | 0 | -5.77833E-03 | 8.21103E-05 | -8.65867E-06 |
| 13 | 0 | 1.34319E-03 | -2.07768E-05 | 4.03234E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.953 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.441 | mm | 0.0338 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.014 | mm | 0.0481 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
