# Zoom lens, 9 elements, 6.9 to 39 mm, f/1.45 to 1.84

- lens: US5285317A/example-3
- source: US5285317A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 39
- f_number: 1.45 to 1.84
- half_field_deg: 24.54 to 4.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 6.9 to 39 mm at f/1.45 to 1.84, with a half field of 24.54 to
4.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 1.45 | 24.54 | 0.8 | 6.661 | 1.3 | 4.08 | 0.010681 |
| 2 | 16.42 | 1.57 | 10.86 | 8.597 | 2.312 | 4.751 | 4.978 | 0.014423 |
| 3 | 39 | 1.84 | 4.62 | 14.097 | 1 | 10.042 | 1 | 0.010135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.4464 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 23.0374 | 4.9 | 1.60311 / 60.7 | element 2 |
| 3 | -118.8422 | 0.15 | air |  |
| 4 | 16.5717 | 3.4 | 1.60311 / 60.7 | element 3 |
| 5 | 37.959 | d5 | air |  |
| 6 | 17.5286 | 0.9 | 1.60311 / 60.7 | element 4 |
| 7 | 5.3293 | 2.7023 | air |  |
| 8 | -7.3853 | 0.9 | 1.60311 / 60.7 | element 5 |
| 9 | 8.3845 | 2 | 1.80518 / 25.43 | element 6 |
| 10 | 44.1064 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 8.5536 | 3.9 | 1.713 / 53.84 | element 7, asphere |
| 13 | -11.1564 | 0.2 | air |  |
| 14 | 379.5741 | 0.8 | 1.84666 / 23.88 | element 8 |
| 15 | 8.4127 | d15 | air |  |
| 16 | 10.5708 | 3.2 | 1.713 / 53.84 | element 9, asphere |
| 17 | -26.2601 | d17 | air |  |
| 18 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 19 | infinity | 1.21 | air |  |
| 20 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.2422E-04 | -8.0748E-06 | 8.3811E-08 |
| 16 | 0 | -2.1782E-04 | 5.3798E-06 | -1.2592E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.42 | mm | 0.0657 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
