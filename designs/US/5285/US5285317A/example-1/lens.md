# Zoom lens, 10 elements, 6.69 to 50.5 mm, f/1.4 to 2.22

- lens: US5285317A/example-1
- source: US5285317A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 50.5
- f_number: 1.4 to 2.22
- half_field_deg: 25.21 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
2 aspheric surfaces. The focal length is 6.69 to 50.5 mm at f/1.4 to 2.22, with a half field of
25.21 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 1.4 | 25.21 | 1 | 13.486 | 2.2 | 1 | 0.100054 |
| 2 | 18.4 | 1.64 | 9.71 | 9.366 | 7.604 | 7.086 | 1.996 | 0.099908 |
| 3 | 50.5 | 2.22 | 3.57 | 13.745 | 1 | 14.686 | 1 | 0.099093 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.5085 | 1 | 1.78472 / 25.71 | element 1 |
| 2 | 22.1594 | 5.7 | 1.6223 / 53.2 | element 2 |
| 3 | -56.4987 | 0.15 | air |  |
| 4 | 21.949 | 3.3 | 1.60311 / 60.7 | element 3 |
| 5 | 66.4458 | d5 | air |  |
| 6 | -227.5863 | 0.9 | 1.713 / 53.84 | element 4 |
| 7 | 10.3888 | 2.3 | air |  |
| 8 | -10.4469 | 0.8 | 1.713 / 53.84 | element 5 |
| 9 | 8.6473 | 2.7 | 1.84666 / 23.88 | element 6 |
| 10 | 50.5924 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.5146 | 4.4 | 1.713 / 53.84 | element 7, asphere |
| 13 | -39.3761 | 0.2 | air |  |
| 14 | 10.3692 | 3.984 | 1.713 / 53.84 | element 8 |
| 15 | -54.1837 | 0.9867 | 1.78472 / 25.71 | element 9 |
| 16 | 5.3437 | d16 | air |  |
| 17 | 8.4466 | 4.7 | 1.48749 / 70.2 | element 10, asphere |
| 18 | -17.4389 | d18 | air |  |
| 19 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 20 | infinity | 1.21 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.4419E-04 | -8.3553E-07 | 7.2844E-10 |
| 17 | 0 | -2.3971E-04 | -8.3744E-07 | -4.5542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 50.5 | mm | 0.202 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
