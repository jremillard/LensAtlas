# Zoom lens, 14 elements, 8.15 to 24.51 mm, f/4.08

- lens: US11221463B2/example-5
- source: US11221463B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.15 to 24.51
- f_number: 4.08
- half_field_deg: 57.07 to 23.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 8 aspheric surfaces. The focal length is 8.15 to 24.51 mm at f/4.08,
with a half field of 57.07 to 23.43 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.15 | 4.08 | 57.07 | 25.83 | 23.3 | 1 |
| 2 | 14.14 | 4.08 | 37.635 | 8.69 | 14.36 | 15.95 |
| 3 | 24.51 | 4.08 | 23.43 | 2 | 4.72 | 37.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.251 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 19.683 | 1.82 | air |  |
| 3 | 19.397 | 2.03 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 11.656 | 12.98 | air | asphere |
| 5 | -50.99 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 44.992 | 4.8 | 1.90043 / 37.37 | element 4 |
| 7 | -66.245 | 1.5 | air |  |
| 8 | -33.708 | 1 | 1.59522 / 67.74 | element 5 |
| 9 | 155.837 | d9 | air |  |
| 10 | 34.594 | 2.5 | 1.55332 / 71.68 | element 6, asphere |
| 11 | -2616.25 | d11 | air | asphere |
| 12 | infinity | 1.3 | air | stop |
| 13 | 16.181 | 5.73 | 1.497 / 81.54 | element 7, asphere |
| 14 | -54.737 | 2.07 | air | asphere |
| 15 | 26.845 | 1.45 | 1.437 / 95.1 | element 8 |
| 16 | 122.794 | 1 | 1.816 / 46.62 | element 9 |
| 17 | 15.549 | 0.79 | air |  |
| 18 | 37.655 | 3.94 | 1.497 / 81.61 | element 10 |
| 19 | -11.558 | 0.9 | 1.816 / 46.62 | element 11 |
| 20 | 40.5 | 4.41 | 1.54072 / 47.23 | element 12 |
| 21 | -15.125 | d21 | air |  |
| 22 | 63.681 | 4.8 | 1.4971 / 81.56 | element 13, asphere |
| 23 | -32.121 | 1 | air | asphere |
| 24 | -26.3 | 1.5 | 2.001 / 29.13 | element 14 |
| 25 | -41.916 | 15.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.15752E-05 | -5.74948E-08 | 6.26669E-11 | -3.53264E-13 |
| 4 | -0.763 | -9.34634E-06 | 3.69675E-08 | -7.49656E-10 | 1.01367E-12 |
| 10 | 0 | -7.98686E-06 | 9.90871E-08 | 0 | 0 |
| 11 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 |
| 13 | 0 | -1.69409E-05 | -1.73022E-08 | -2.80686E-10 | 0 |
| 14 | 0 | 2.09498E-05 | -5.10466E-08 | 6.19485E-12 | 0 |
| 22 | 0 | 3.73317E-05 | -8.88133E-08 | 0 | 0 |
| 23 | 0 | 6.43976E-05 | -1.82148E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.07 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.51 | mm | 0.098 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
