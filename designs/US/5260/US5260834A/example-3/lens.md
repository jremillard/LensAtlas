# Zoom lens, 8 elements, 7.73 to 19.64 mm, f/2.77 to 4.05

- lens: US5260834A/example-3
- source: US5260834A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.64
- f_number: 2.77 to 4.05
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 7.73 to 19.64 mm at f/2.77 to 4.05, with a half field
of 22.2 to 8.8 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.77 | 22.2 | 0.763 | 6.277 | 4.273 | 0.611 | 0.999746 |
| 2 | 12.32 | 3.22 | 14.3 | 3.973 | 3.067 | 2.848 | 2.035 | 1.000511 |
| 3 | 19.64 | 4.05 | 8.8 | 6.24 | 0.8 | 0.8 | 4.084 | 1.000004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5049 | 0.8978 | 1.84666 / 23.78 | element 1 |
| 2 | 10.5005 | 0.7694 | air |  |
| 3 | 19.8228 | 2.3338 | 1.6968 / 56.49 | element 2 |
| 4 | -21.2277 | d4 | air |  |
| 5 | -12.5918 | 0.6118 | 1.6968 / 56.49 | element 3 |
| 6 | 5.9734 | 0.0302 | air |  |
| 7 | 5.5266 | 1.4697 | 1.84666 / 23.78 | element 4 |
| 8 | 9.6937 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.1682 | 2.9793 | 1.6935 / 53.23 | element 5, asphere |
| 11 | -17.4785 | 0.902 | air |  |
| 12 | 24.9893 | 0.9308 | 1.84666 / 23.78 | element 6 |
| 13 | 3.9371 | 1.2093 | air |  |
| 14 | 5.9508 | 1.7629 | 1.6935 / 53.23 | element 7, asphere |
| 15 | 17.6297 | d15 | air |  |
| 16 | 11.009 | 1.5 | 1.69895 / 30.12 | element 8 |
| 17 | 15.5765 | 0.5 | air |  |
| 18 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 19 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -8.5931E-04 | -2.5833E-05 | -5.5901E-07 |
| 14 | 0 | -5.5807E-04 | -5.2489E-05 | 5.6295E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.64 | mm | 0.0786 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
