# Zoom lens, 7 elements, 4.52161 to 12.89602 mm, f/2.5234 to 4.5401

- lens: US6785056B2/example-4
- source: US6785056B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52161 to 12.89602
- f_number: 2.5234 to 4.5401
- half_field_deg: 28.95 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 7 elements and 3 aspheric surfaces. The focal length is 4.52161 to
12.89602 mm at f/2.5234 to 4.5401, with a half field of 28.95 to 10.95 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.52161 | 2.5234 | 28.95 | 14.08487 | 2 | 1.2 |
| 2 | 8.70287 | 3.5716 | 16.05 | 4.78144 | 8.61349 | 0.6 |
| 3 | 12.89602 | 4.5401 | 10.95 | 1.5 | 14.24568 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.526 | 0.7 | 1.6935 / 53.21 | element 1 |
| 2 | 6.9963 | 2.4 | air | asphere |
| 3 | 15.5562 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 35.457 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 6.8717 | 1.7 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -32.7562 | 0.2 | air |  |
| 8 | 10.9848 | 1.5 | 1.7725 / 49.6 | element 4 |
| 9 | -57.7545 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 4.8088 | d10 | air |  |
| 11 | -23.4086 | 1.5 | 1.48749 / 70.23 | element 6 |
| 12 | -9.0966 | d12 | air |  |
| 13 | 9.0801 | 1.5 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 50 | 0.5 | air |  |
| 15 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2048 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.6705E-04 | 1.8556E-05 | -5.2741E-07 |
| 6 | 0 | -5.6147E-04 | 1.958E-05 | -2.9306E-06 |
| 13 | 0 | -9.7948E-04 | 4.3215E-05 | -2.2531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52161 | mm | 0.0181 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.70287 | mm | 0.0348 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.89602 | mm | 0.0516 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2048 | mm | 0.05 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2048 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces of the zoom had been taken from the row for an object at 20 cm. The rows for an object
  at infinity were put in their place; only with them the image falls on the printed image plane.
- The patent also prints the spaces for an object at 20 cm. They are not in the table here.
- At position 2 the paraxial focus lies 0.16 mm behind the printed image plane. At the other two
  positions it lies on it. One of the spaces of position 2 may be a misprint; they stay as printed.
