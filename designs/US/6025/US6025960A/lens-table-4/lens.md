# Zoom lens, 8 elements, 25.8 to 97 mm, f/4.6 to 10.2

- lens: US6025960A/lens-table-4
- source: US6025960A
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 97
- f_number: 4.6 to 10.2
- half_field_deg: 32.8 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 25.8 to 97 mm at f/4.6 to 10.2, with a half field of
32.8 to 10 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 25.8 | 4.6 | 32.8 | 2.5303 | 10.2546 | 5.416885 |
| 2 | 50 | 6.85 | 18.6 | 8.8015 | 4.5465 | 23.204898 |
| 3 | 97 | 10.2 | 10 | 12.8311 | 1.0518 | 56.628942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.217 | 1.2823 | 1.84666 / 23.78 | element 1 |
| 2 | 309.0936 | 0.2555 | air |  |
| 3 | 17.8461 | 2.7575 | 1.53966 / 47.32 | element 2 |
| 4 | -230.6629 | d4 | air |  |
| 5 | -13.5988 | 1.2322 | 1.69622 / 47.74 | element 3 |
| 6 | 46.1499 | 1.5165 | 1.78472 / 25.68 | element 4 |
| 7 | -36.5493 | 1.0972 | air |  |
| 8 | infinity | 1.8987 | air | stop |
| 9 | 18.7104 | 1.3551 | 1.78472 / 25.68 | element 5 |
| 10 | 9.993 | 4.9363 | 1.63246 / 63.82 | element 6 |
| 11 | -16.5143 | d11 | air | asphere |
| 12 | -14.2333 | 2.4867 | 1.71736 / 29.51 | element 7, asphere |
| 13 | -11.6116 | 1.1649 | air |  |
| 14 | -10.4652 | 1.2945 | 1.65806 / 63.7 | element 8 |
| 15 | 72.4324 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.4894 | 1.172E-04 | 2.0128E-07 | 2.9664E-11 | -2.7017E-10 |
| 12 | 1.2151 | 1.4039E-04 | 3.6289E-07 | 3.8524E-10 | 9.0212E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
