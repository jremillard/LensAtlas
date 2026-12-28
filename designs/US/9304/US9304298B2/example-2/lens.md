# Zoom lens, 10 elements, 3.91 to 18.8 mm, f/4.03 to 5.43

- lens: US9304298B2/example-2
- source: US9304298B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.91 to 18.8
- f_number: 4.03 to 5.43
- half_field_deg: 44.67 to 10.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 11 aspheric surfaces. The focal length is 3.91 to 18.8 mm at f/4.03 to
5.43, with a half field of 44.67 to 10.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.91 | 4.03 | 44.675 | 0.5 | 10.33 | 5.13 | 1.51 | 1.64 |
| 2 | 8.54 | 5.08 | 22.625 | 4.44 | 6.39 | 1.62 | 2.7 | 3.96 |
| 3 | 18.8 | 5.43 | 10.41 | 9.93 | 0.9 | 0.9 | 3.26 | 4.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6181.608 | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 9.966 | 2.15 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 12.086 | 2.84 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -11.596 | d6 | air | asphere |
| 7 | -15.573 | 0.49 | 1.7432 / 49.29 | element 3, asphere |
| 8 | 5.199 | 1.1 | air | asphere |
| 9 | -75.708 | 0.5 | 1.6968 / 55.53 | element 4 |
| 10 | 19.492 | 0.2 | air |  |
| 11 | 9.192 | 1.19 | 1.82115 / 24.06 | element 5, asphere |
| 12 | 296.829 | d12 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 6.476 | 2.6 | 1.61881 / 63.85 | element 6, asphere |
| 15 | -13.494 | 2.36 | air | asphere |
| 16 | 10.901 | 0.4 | 2.001 / 29.13 | element 7 |
| 17 | 3.587 | 2.77 | 1.4971 / 81.56 | element 8 |
| 18 | -44.262 | d18 | air | asphere |
| 19 | -27.23 | 0.4 | 1.7859 / 44.2 | element 9 |
| 20 | 7.207 | d20 | air |  |
| 21 | 16.474 | 2.98 | 1.53071 / 55.69 | element 10, asphere |
| 22 | -7.572 | 2.18 | air | asphere |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.89595E-04 | 1.80336E-06 | -6.11145E-08 | 5.37248E-10 |
| 6 | 0 | 8.72575E-05 | 2.26896E-06 | -7.32667E-08 | 8.18844E-10 |
| 7 | 0 | 1.12197E-03 | -5.10784E-05 | -2.79168E-06 | 1.16978E-07 |
| 8 | 0 | -2.58679E-04 | 8.28937E-05 | 7.25167E-06 | -1.50418E-06 |
| 11 | 0 | -1.50684E-03 | 3.27739E-05 | 2.14545E-05 | -7.98449E-07 |
| 12 | 0 | -1.00574E-03 | -2.22312E-05 | 1.39239E-05 | 0 |
| 14 | 0 | -5.89917E-04 | -7.2415E-06 | 0 | 0 |
| 15 | 0 | 3.19972E-04 | -7.84875E-06 | 2.86898E-07 | 0 |
| 18 | 0 | -1.3306E-04 | 7.9701E-06 | -5.84876E-06 | 0 |
| 21 | 0 | 5.82829E-04 | 0 | 0 | 0 |
| 22 | 0 | 1.6596E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.91 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.675 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.54 | mm | 0.0342 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.625 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.8 | mm | 0.0752 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.41 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
