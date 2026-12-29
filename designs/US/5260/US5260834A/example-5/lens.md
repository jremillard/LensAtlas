# Zoom lens, 7 elements, 7.5 to 24 mm, f/2.62 to 4.21

- lens: US5260834A/example-5
- source: US5260834A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 24
- f_number: 2.62 to 4.21
- half_field_deg: 22.8 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 7.5 to 24 mm at f/2.62 to 4.21, with a half field of
22.8 to 7.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.62 | 22.8 | 0.763 | 8.905 | 5.364 | 3.78 | 0.999874 |
| 2 | 13.42 | 3.08 | 13.2 | 5.939 | 3.728 | 3.668 | 5.476 | 0.999916 |
| 3 | 24 | 4.21 | 7.5 | 8.968 | 0.7 | 0.721 | 8.422 | 1.000345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9353 | 0.8118 | 1.84666 / 23.78 | element 1 |
| 2 | 12.7786 | 0.6952 | air |  |
| 3 | 19.3013 | 2.4356 | 1.6968 / 56.49 | element 2 |
| 4 | -35.406 | d4 | air |  |
| 5 | -24.6054 | 0.7986 | 1.6968 / 56.49 | element 3 |
| 6 | 5.4442 | 0.6944 | air |  |
| 7 | 5.8118 | 1.1753 | 1.84666 / 23.78 | element 4 |
| 8 | 9.2278 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.5808 | 2.7787 | 1.6935 / 53.23 | element 5, asphere |
| 11 | -24.4747 | 0.8598 | air |  |
| 12 | 46.954 | 0.7006 | 1.84666 / 23.78 | element 6 |
| 13 | 5.5217 | 1.1696 | air |  |
| 14 | 5.864 | 1.6469 | 1.6935 / 53.23 | element 7, asphere |
| 15 | 12.2989 | d15 | air |  |
| 16 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 17 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.375 | air |  |
| 19 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.235E-04 | -2.3201E-05 | -5.4541E-08 |
| 14 | 0 | -1.5595E-03 | -2.355E-06 | -4.028E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.42 | mm | 0.0537 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
