# Zoom lens, 7 elements, 1.6 to 4.6 mm, f/2.44 to 4.1

- lens: US6721106B2/example-8
- source: US6721106B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.6 to 4.6
- f_number: 2.44 to 4.1
- half_field_deg: 38.2 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 7 elements and 4
aspheric surfaces. The focal length is 1.6 to 4.6 mm at f/2.44 to 4.1, with a half field of 38.2 to
14.4 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 1.6 | 2.44 | 38.2 | 2.923 | 7.717 | 0.897 | 1.207061 |
| 2 | 3 | 3.37 | 21.9 | 4.841 | 2.047 | 4.648 | 1.20984 |
| 3 | 4.6 | 4.1 | 14.4 | 3.019 | 1 | 7.518 | 1.21126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.967 | 0.8 | 1.7545 / 51.57 | element 1 |
| 2 | 3.205 | d2 | air |  |
| 3 | 14.015 | 1 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 2.338 | 2.084 | air | asphere |
| 5 | 5.334 | 3.47 | 1.84666 / 23.82 | element 3 |
| 6 | 8.028 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 4.296 | 3.644 | 1.7605 / 50.55 | element 4 |
| 9 | -4.2 | 0.01 | 1.514 / 42.83 | element 5 |
| 10 | -4.2 | 0.75 | 1.84666 / 23.82 | element 6 |
| 11 | -159.225 | d11 | air | asphere |
| 12 | -8.166 | 2.207 | 1.5251 / 56.38 | element 7 |
| 13 | -3.963 | 0.5 | air | asphere |
| 14 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.9149E-03 | 1.4015E-03 | -3.7347E-04 | 3.101E-05 |
| 4 | 0 | -6.7645E-03 | -6.0143E-05 | -4.6412E-04 | 0 |
| 11 | 0 | 3.7565E-03 | 6.6871E-04 | -8.0434E-05 | 0 |
| 13 | 0 | 5.2954E-03 | -7.558E-04 | 1.5734E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.6 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 3 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 4.6 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
