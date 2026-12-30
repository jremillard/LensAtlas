# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8

- lens: US6844987B2/example-3
- source: US6844987B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 5.6 to 7.8
- half_field_deg: 41.2 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system for covering
superwide-angle area". It has 6 elements and 4 aspheric surfaces. The focal length is 24.7 to 48.5
mm at f/5.6 to 7.8, with a half field of 41.2 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 24.7 | 5.6 | 41.2 | 7.16 | 6.340034 |
| 2 | 34.8 | 6.3 | 31.87 | 3.93 | 15.895701 |
| 3 | 48.5 | 7.8 | 24.3 | 1.69 | 28.893925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.119 | 0.9 | 1.76182 / 26.5 | element 1 |
| 2 | 15.269 | 0.15 | air |  |
| 3 | 12.051 | 3 | 1.6841 / 31.3 | element 2, asphere |
| 4 | -31.922 | 3.3 | air | asphere |
| 5 | -133.555 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 16.67 | 3.6 | 1.72342 / 38 | element 4 |
| 7 | -11.346 | d7 | air |  |
| 8 | -31 | 3.1 | 1.5247 / 56.2 | element 5, asphere |
| 9 | -21.108 | 4.15 | air | asphere |
| 10 | -8.709 | 1.3 | 1.8042 / 46.5 | element 6 |
| 11 | -39.469 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.031876 | -9.8609E-05 | 2.7001E-06 | -6.1265E-08 | 1.6555E-09 | -2.9432E-11 |
| 4 | 0.520132 | 1.7694E-04 | 2.8158E-06 | 4.3221E-08 | 9.5704E-09 | -7.0674E-10 |
| 8 | 1.3154 | 3.935E-05 | 2.0192E-06 | -4.6044E-08 | 4.4281E-10 | -2.3673E-13 |
| 9 | -0.409474 | -9.9653E-05 | 1.9616E-06 | -7.487E-08 | 8.766E-10 | -6.3598E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.88 | mm | 0.0635 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.9 | mm | 0.116 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 10 is printed as 8.709 and taken as -8.709. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Stop: the text calls its place optional and recommends the space between surfaces 4 and 5.
