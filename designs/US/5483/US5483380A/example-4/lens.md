# Zoom lens, 9 elements, 34.994 to 79.92 mm, f/3.6 to 8.22

- lens: US5483380A/example-4
- source: US5483380A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.994 to 79.92
- f_number: 3.6 to 8.22
- half_field_deg: 31.69 to 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having high zoom
ratio and wide view angle". It has 9 elements and one aspheric surface. The focal length is 34.994
to 79.92 mm at f/3.6 to 8.22, with a half field of 31.69 to 15.12 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 34.994 | 3.6 | 31.69 | 11.886 | 6.07785 |
| 2 | 54.96 | 5.65 | 21.45 | 5.946 | 24.652841 |
| 3 | 79.92 | 8.22 | 15.12 | 2.697 | 47.855851 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.612 | 1.3 | 1.6583 / 57.33 | element 1 |
| 2 | -84.007 | 1.8 | air |  |
| 3 | 17.236 | 2.34 | 1.66892 / 44.98 | element 2 |
| 4 | 47.927 | 1.2 | air |  |
| 5 | -43.062 | 1.2 | 1.801 / 34.97 | element 3 |
| 6 | 38.181 | 0.7 | air |  |
| 7 | 51.336 | 2.16 | 1.5725 / 57.76 | element 4 |
| 8 | -39.936 | 2.4 | air | asphere |
| 9 | 31.441 | 4.38 | 1.61765 / 55.05 | element 5 |
| 10 | -8.94 | 1.2 | 1.79952 / 42.24 | element 6 |
| 11 | -18.73 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -20.146 | 2.04 | 1.66998 / 39.27 | element 7 |
| 14 | -13.667 | 2.82 | air |  |
| 15 | -13.74 | 1.2 | 1.63854 / 55.38 | element 8 |
| 16 | -52.693 | 3.61 | air |  |
| 17 | -12.882 | 1.8 | 1.6968 / 55.52 | element 9 |
| 18 | -26.219 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.8719E-05 | 1.4994E-07 | -6.9203E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.994 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.08 | mm | 0.0243 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.96 | mm | 0.22 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.65 | mm | 0.0986 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 79.92 | mm | 0.32 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.86 | mm | 0.191 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
