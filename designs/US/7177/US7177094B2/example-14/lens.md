# Zoom lens, 10 elements, 2.50881 to 7.49747 mm, f/2.6859 to 4.5092

- lens: US7177094B2/example-14
- source: US7177094B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.50881 to 7.49747
- f_number: 2.6859 to 4.5092
- half_field_deg: 39.7 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.50881 to 7.49747 mm at
f/2.6859 to 4.5092, with a half field of 39.7 to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.50881 | 2.6859 | 39.7 | 11.53831 | 1.10008 | 1.0863 |
| 2 | 4.33366 | 3.4516 | 24.8 | 5.32706 | 4.40521 | 4.0001 |
| 3 | 7.49747 | 4.5092 | 14.5 | 0.89925 | 1.29951 | 11.52593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.3459 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 4.6083 | 1.7 | air | asphere |
| 3 | infinity | 6.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 54.82 | 2.2 | 1.71736 / 29.52 | element 2 |
| 6 | -8.5 | 0.7 | 1.8061 / 40.92 | element 3 |
| 7 | 8.4123 | 0.35 | air |  |
| 8 | 8.8098 | 1.4 | 1.71736 / 29.52 | element 4 |
| 9 | 131.4438 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 3.6905 | 1.8 | 1.6935 / 53.21 | element 5, asphere |
| 12 | 6.9 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 3.5205 | 0.6 | air |  |
| 14 | 41.406 | 1.5 | 1.48749 / 70.23 | element 7 |
| 15 | -7.873 | d15 | air |  |
| 16 | 7.3983 | 1.4 | 1.48749 / 70.23 | element 8 |
| 17 | 22.6658 | d17 | air |  |
| 18 | infinity | 4 | air |  |
| 19 | 8.8186 | 1.8 | 1.6935 / 53.21 | element 9, asphere |
| 20 | -6 | 0.7 | 1.84666 / 23.78 | element 10 |
| 21 | 24.3642 | 0.7 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.3839E-03 | -4.9944E-06 | -3.2538E-06 |
| 11 | 0 | -1.193E-03 | -2.3404E-05 | -8.1742E-06 |
| 19 | 0 | -1.3986E-04 | -1.5479E-04 | 1.5996E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.50881 | mm | 0.01 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 4.33366 | mm | 0.0173 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 7.49747 | mm | 0.03 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the spaces d15 and d17 also for an object at 162.656 from surface 1 (d15 =
  1.02955, 4.22279 at the first two positions). This file has the values for infinity.
