# Zoom lens, 8 elements, 5.43 to 15.8 mm, f/2.7116 to 4.5293

- lens: US7872806B2/example-5
- source: US7872806B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.43 to 15.8
- f_number: 2.7116 to 4.5293
- half_field_deg: 31.75 to 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.43 to 15.8 mm at f/2.7116 to 4.5293, with a
half field of 31.75 to 12.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.43 | 2.7116 | 31.75 | 13.12435 | 0.8188 | 0.6 | 1.4 | 2.71758 |
| 2 | 10.612 | 3.7726 | 17.85 | 4.47821 | 1.71785 | 2.00387 | 8.20925 | 2.25155 |
| 3 | 15.8 | 4.5293 | 12.25 | 0.5 | 0.5 | 4.09707 | 11.9374 | 1.62627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9959 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 17.9366 | 0.8 | air | asphere |
| 3 | 122.3665 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 6.15 | 1.9 | air |  |
| 5 | infinity | 4.1 | 1.56883 / 56.36 |  |
| 6 | infinity | 3.9 | 1.56883 / 56.36 |  |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 0.5928 | air | stop |
| 9 | 14.1418 | 3 | 1.8061 / 40.92 | element 3, asphere |
| 10 | -138.1914 | d10 | air |  |
| 11 | 9.2691 | 3.2 | 1.48749 / 70.23 | element 4 |
| 12 | -18.4588 | 1.0064 | 1.84666 / 23.78 | element 5 |
| 13 | 7.4386 | 0.5 | air |  |
| 14 | 9.1725 | 2.4 | 1.80518 / 25.42 | element 6 |
| 15 | -16.417 | d15 | air |  |
| 16 | 44.6119 | 0.8 | 1.84666 / 23.78 | element 7 |
| 17 | 8.9511 | d17 | air | asphere |
| 18 | 11.255 | 2.6 | 1.58913 / 61.26 | element 8 |
| 19 | 673.2282 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.1855E-04 | 3.4923E-07 | 0 | 0 |
| 9 | 5.153 | -2.434E-04 | -7.4872E-06 | 2.0515E-07 | -1.0188E-08 |
| 17 | -3.7152 | 1.2209E-03 | -1.7576E-05 | 2.581E-06 | -1.2193E-07 |
| 19 | 1.4583 | -1.5578E-04 | -1.1072E-05 | 5.6481E-07 | -8.6742E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.43 | mm | 0.0217 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.612 | mm | 0.0424 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.8 | mm | 0.0632 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
