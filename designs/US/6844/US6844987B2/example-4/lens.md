# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 6.8

- lens: US6844987B2/example-4
- source: US6844987B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 5.6 to 6.8
- half_field_deg: 41.2 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system for covering
superwide-angle area". It has 6 elements and 4 aspheric surfaces. The focal length is 24.7 to 48.5
mm at f/5.6 to 6.8, with a half field of 41.2 to 24.3 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 5.6 | 41.2 | 6.57 | 7.57106 |
| 2 | 34.8 | 6 | 31.87 | 3.18 | 17.705711 |
| 3 | 48.5 | 6.8 | 24.3 | 0.83 | 31.479233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.283 | 0.9 | 1.72825 / 28.3 | element 1 |
| 2 | 11.559 | 0.15 | air |  |
| 3 | 10.403 | 3 | 1.6841 / 31.3 | element 2, asphere |
| 4 | -21.877 | 3.3 | air | asphere |
| 5 | -150.218 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 15.344 | 3.6 | 1.72342 / 38 | element 4 |
| 7 | -11.345 | d7 | air |  |
| 8 | -52.443 | 3.1 | 1.5247 / 56.2 | element 5, asphere |
| 9 | -22.217 | 4.15 | air | asphere |
| 10 | -8.9133 | 1.3 | 1.8042 / 46.5 | element 6 |
| 11 | -57.712 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.015066 | -1.22E-04 | 1.9127E-06 | 4.0644E-08 | 1.1997E-08 | -2.8276E-10 |
| 4 | -1.4875 | 1.62E-04 | 1.0646E-06 | 1.9147E-07 | 1.0384E-08 | -2.0742E-10 |
| 8 | 1.3154 | 1.3857E-05 | 2.1847E-06 | -3.8596E-08 | 2.9601E-10 | -1.0769E-12 |
| 9 | -0.237742 | -1.14E-04 | 1.8482E-06 | -6.709E-08 | 9.1198E-10 | -7.866E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.57 | mm | 0.0303 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.7 | mm | 0.0708 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.51 | mm | 0.126 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
