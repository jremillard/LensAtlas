# Zoom lens, 10 elements, 14.35 to 40.94 mm, f/3.64 to 5.83

- lens: US9602733B2/example-7
- source: US9602733B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.94
- f_number: 3.64 to 5.83
- half_field_deg: 41.69 to 14.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 7 aspheric surfaces. The focal length
is 14.35 to 40.94 mm at f/3.64 to 5.83, with a half field of 41.69 to 14.91 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.69 | 13.94 | 2.92 | 3.92 |
| 2 | 24.24 | 4.45 | 24.03 | 5.23 | 6.68 | 5.51 |
| 3 | 40.94 | 5.83 | 14.91 | 0.6 | 11.24 | 10.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.968 | 0.8 | 1.883 / 40.76 | element 1 |
| 2 | 11.379 | 3.5 | air |  |
| 3 | -46.903 | 0.5 | 1.854 / 40.39 | element 2, asphere |
| 4 | 26.303 | 0.2 | air | asphere |
| 5 | 13.197 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 23.113 | d6 | air |  |
| 7 | 13.67 | 1.96 | 1.497 / 81.54 | element 4, asphere |
| 8 | -861.231 | 1 | air |  |
| 9 | infinity | 1.96 | air | stop |
| 10 | 13.091 | 3.46 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -11.195 | 0.6 | 1.80518 / 25.42 | element 6 |
| 12 | -26.893 | 0.56 | air |  |
| 13 | -29.575 | 1.2 | 1.7725 / 49.6 | element 7 |
| 14 | -23.15 | d14 | air | asphere |
| 15 | 30.615 | 0.4 | 1.76802 / 49.24 | element 8 |
| 16 | 12.667 | 1.2 | air | asphere |
| 17 | 60.983 | 0.4 | 1.7725 / 49.6 | element 9 |
| 18 | 16.301 | d18 | air |  |
| 19 | -46.698 | 2.7 | 1.76802 / 49.24 | element 10 |
| 20 | -19.831 | 12 | air | asphere |
| 21 | infinity | 3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.17035E-05 | -7.69848E-07 | 9.74662E-09 |
| 4 | 0 | 1.51523E-04 | -2.62626E-07 | 1.1823E-08 |
| 7 | 0 | -2.26957E-05 | -1.45234E-06 | 1.25258E-08 |
| 10 | 0 | 2.52188E-05 | 1.51156E-06 | 6.89294E-08 |
| 14 | 0 | 1.68569E-04 | 6.35388E-07 | 1.13058E-07 |
| 16 | 0 | 1.43321E-04 | 7.31759E-07 | -3.70416E-08 |
| 20 | 0 | -1.64132E-05 | -1.80022E-07 | 2.29197E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.69 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 40.94 | mm | 0.164 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
