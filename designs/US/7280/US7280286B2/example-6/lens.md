# Zoom lens, 17 elements, 18.5 to 131 mm, f/3.6 to 5.9

- lens: US7280286B2/example-6
- source: US7280286B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.6 to 5.9
- half_field_deg: 40.35 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.6 to 5.9, with a half field of 40.35 to
6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 40.35 | 1.9 | 22.13 | 21.63 | 2.56 | 12.81 | 38.070247 |
| 2 | 50 | 4.9 | 16 | 24.96 | 9.88 | 9.38 | 10.38 | 4.99 | 53.868497 |
| 3 | 131 | 5.9 | 6.3 | 49.71 | 3.31 | 2.81 | 14.27 | 1.1 | 66.517395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.8523 | 2 | 1.801 / 35 | element 1 |
| 2 | 55.2795 | 8.1 | 1.48749 / 70.5 | element 2 |
| 3 | -337.1774 | 0.1 | air |  |
| 4 | 58.3431 | 5.1 | 1.6968 / 55.5 | element 3 |
| 5 | 612.9255 | d5 | air |  |
| 6 | 62.8256 | 0.15 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 59.8339 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 13.3582 | 6.5 | air |  |
| 9 | -30.3165 | 1 | 1.7859 / 44.2 | element 6 |
| 10 | 63.2494 | 0.3 | air |  |
| 11 | 32.1581 | 4.3 | 1.84666 / 23.8 | element 7 |
| 12 | -32.1581 | 0.4 | air |  |
| 13 | -25.5055 | 1 | 1.79952 / 42.2 | element 8 |
| 14 | 2360.3162 | d14 | air |  |
| 15 | 49.7499 | 2.7 | 1.64 / 60.1 | element 9 |
| 16 | -34.825 | 0.1 | air |  |
| 17 | 27.6293 | 3.7 | 1.48749 / 70.5 | element 10 |
| 18 | -27.6293 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -539.4372 | d19 | air |  |
| 20 | -36.7502 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | 23.2312 | 0.09 | air |  |
| 22 | 23.887 | 2.1 | 1.84666 / 23.8 | element 13 |
| 23 | 92.1856 | d23 | air |  |
| 24 | 106.3941 | 4.6 | 1.49782 / 82.6 | element 14 |
| 25 | -24.6292 | 0.1 | air |  |
| 26 | 53.6511 | 5.2 | 1.48749 / 70.5 | element 15 |
| 27 | -25.5245 | 1.2 | air |  |
| 28 | -24.8022 | 0.09 | 1.55389 / 38.1 | element 16, asphere |
| 29 | -23.6209 | 1.2 | 1.801 / 35 | element 17 |
| 30 | -113.9655 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.211E-06 | -2.4658E-08 | 4.8081E-11 | -4.1934E-14 |
| 28 | 0 | -1.195E-05 | -1.9057E-09 | -1.206E-10 | 6.816E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
