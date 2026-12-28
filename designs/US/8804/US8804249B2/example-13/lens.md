# Zoom lens, 9 elements, 5.05 to 19.43 mm, f/2 to 2.99

- lens: US8804249B2/example-13
- source: US8804249B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 19.43
- f_number: 2 to 2.99
- half_field_deg: 38.33 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 3 aspheric surfaces. The focal length is 5.05 to 19.43 mm at f/2 to
2.99, with a half field of 38.33 to 11.1 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2 | 38.33 | 0.3 | 19.42 | 5.61 | 3 |
| 2 | 9.89 | 2.41 | 21.41 | 6.91 | 7.87 | 7.09 | 5 |
| 3 | 19.43 | 2.99 | 11.095 | 15.1 | 1.45 | 10.68 | 7.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.186 | 2.07 | 1.497 / 81.54 | element 1 |
| 2 | -87.337 | d2 | air |  |
| 3 | -4069.895 | 0.7 | 1.883 / 40.76 | element 2 |
| 4 | 8.235 | 3.69 | air |  |
| 5 | -23.719 | 0.6 | 1.883 / 40.76 | element 3 |
| 6 | 394.297 | 0.2 | air |  |
| 7 | 22.297 | 1.59 | 1.92286 / 18.9 | element 4 |
| 8 | -183.777 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.434 | 2.22 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -30.784 | 0.1 | air | asphere |
| 12 | 8.159 | 2.15 | 1.883 / 40.76 | element 6 |
| 13 | -42.052 | 0.01 | 1.56384 / 60.67 | element 7 |
| 14 | -42.052 | 0.6 | 1.80518 / 25.42 | element 8 |
| 15 | 4.407 | d15 | air |  |
| 16 | 8.807 | 1.8 | 1.52542 / 55.78 | element 9, asphere |
| 17 | 43.392 | d17 | air |  |
| 18 | infinity | 0.3 | 1.54771 / 62.9 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.92208E-04 | -4.61047E-06 | -7.55152E-08 |
| 11 | 0 | 1.13948E-04 | -3.51648E-06 | 0 |
| 16 | 0 | -1.69962E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.89 | mm | 0.0396 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 19.43 | mm | 0.0777 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
