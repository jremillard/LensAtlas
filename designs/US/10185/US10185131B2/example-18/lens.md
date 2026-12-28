# Zoom lens, 8 elements, 14.2 to 39.76 mm, f/3.9 to 6.5

- lens: US10185131B2/example-18
- source: US10185131B2
- example: Example 18, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.2 to 39.76
- f_number: 3.9 to 6.5
- half_field_deg: 42.82 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 8 elements and 9 aspheric surfaces. The focal length is 14.2 to
39.76 mm at f/3.9 to 6.5, with a half field of 42.82 to 15.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 14.2 | 3.9 | 42.82 | 18.37 | 13.13 | 2.42 |
| 2 | 23.76 | 4.8 | 25.88 | 8.34 | 11.43 | 10.69 |
| 3 | 39.76 | 6.5 | 15.7 | 1.4 | 11 | 22.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.491 | 0.95 | 1.72903 / 54.04 | element 1 |
| 2 | 12 | 7.2 | air |  |
| 3 | -28.891 | 1.1 | 1.55332 / 71.68 | element 2, asphere |
| 4 | 221.973 | 1.51 | air | asphere |
| 5 | 34.919 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 53.053 | d6 | air |  |
| 7 | 9.583 | 3 | 1.497 / 81.61 | element 4, asphere |
| 8 | -26.491 | 0.7 | air | asphere |
| 9 | infinity | 0.7 | air | stop |
| 10 | 46.302 | 3 | 1.497 / 81.54 | element 5, asphere |
| 11 | -10.003 | 0.8 | 1.85049 / 40.21 | element 6 |
| 12 | 20 | 1.99 | air |  |
| 13 | -30.59 | 2.47 | 1.77377 / 47.17 | element 7, asphere |
| 14 | -9.892 | d14 | air | asphere |
| 15 | -11.344 | 1 | 1.497 / 81.61 | element 8, asphere |
| 16 | -50.473 | d16 | air | asphere |
| 17 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.85248E-05 | 3.71782E-07 | 0 |
| 4 | 0 | -9.61224E-05 | 4.44893E-07 | 0 |
| 7 | 0 | -7.20814E-07 | 1.26779E-06 | 0 |
| 8 | 0 | 1.60731E-04 | -1.32113E-06 | 0 |
| 10 | 0 | -1.01583E-04 | -6.78458E-06 | 0 |
| 13 | 0 | -1.14019E-04 | 4.12049E-06 | -5.09907E-08 |
| 14 | 0 | -4.00338E-05 | 1.82526E-06 | -1.56473E-08 |
| 15 | 0 | 1.94949E-04 | 0 | 0 |
| 16 | 0 | 1.25752E-04 | -1.39402E-06 | 1.10294E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.0568 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.82 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 23.76 | mm | 0.095 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 39.76 | mm | 0.159 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
