# Zoom lens, 10 elements, 18.5 to 52.999 mm, f/3.57 to 5.8

- lens: US7369324B2/table-i
- source: US7369324B2
- example: Table I, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 52.999
- f_number: 3.57 to 5.8
- half_field_deg: 39.75 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and one
aspheric surface. The focal length is 18.5 to 52.999 mm at f/3.57 to 5.8, with a half field of 39.75
to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.57 | 39.75 | 36.02626 | 5.20191 | 12.32047 | 38.79983 |
| 2 | 31.775 | 4.36 | 25.24 | 13.70069 | 10.02807 | 6.13537 | 52.374822 |
| 3 | 52.999 | 5.8 | 15.6 | 2 | 12.49651 | 2 | 76.039039 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.3542 | 2 | 1.804398 / 39.58 | element 1 |
| 2 | 14.8923 | 9.1138 | air | asphere |
| 3 | 313.3575 | 2 | 1.733997 / 51.47 | element 2 |
| 4 | 28.9589 | 1.1736 | air |  |
| 5 | 25.9778 | 4.3567 | 1.84666 / 23.78 | element 3 |
| 6 | 82.7875 | d6 | air |  |
| 7 | 230.3233 | 1.634 | 1.531717 / 48.84 | element 4 |
| 8 | -49.3813 | 0.2 | air |  |
| 9 | 25.9331 | 2.8425 | 1.567322 / 42.82 | element 5 |
| 10 | -33.6709 | 1.1 | 1.84666 / 23.78 | element 6 |
| 11 | 3054.3493 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | -266.6137 | 1.1 | 1.48749 / 70.23 | element 7 |
| 14 | 37.0117 | d14 | air |  |
| 15 | -129.3274 | 2.625 | 1.51633 / 64.14 | element 8 |
| 16 | -28.3864 | 0.2 | air |  |
| 17 | 266.8718 | 3.4563 | 1.563839 / 60.66 | element 9 |
| 18 | -28.163 | 0.9598 | air |  |
| 19 | -21.5867 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | -34.2053 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4639 | -2.0093E-05 | -7.78E-07 | 3.1674E-06 | -3.5011E-07 | 1.5631E-09 | -4.9635E-12 | 7.5634E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 31.775 | mm | 0.127 | printed | lens table of Table I in text.md |
| f_3 | focal length | position 3 | 52.999 | mm | 0.212 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
