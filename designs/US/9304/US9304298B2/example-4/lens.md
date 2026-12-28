# Zoom lens, 9 elements, 3.82 to 18.35 mm, f/3.95 to 5.57

- lens: US9304298B2/example-4
- source: US9304298B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 18.35
- f_number: 3.95 to 5.57
- half_field_deg: 45.09 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 10 aspheric surfaces. The focal length is 3.82 to 18.35 mm at f/3.95 to
5.57, with a half field of 45.09 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 3.95 | 45.085 | 0.5 | 9.69 | 5.23 | 2.36 | 0.98 |
| 2 | 8.37 | 5.09 | 22.83 | 4.33 | 5.86 | 1.75 | 3.76 | 3.06 |
| 3 | 18.35 | 5.57 | 10.595 | 9.29 | 0.9 | 0.9 | 3.95 | 3.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 9.311 | 2.03 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 11.656 | 2.85 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -10.536 | d6 | air | asphere |
| 7 | -31.34 | 0.5 | 1.85075 / 40.16 | element 3, asphere |
| 8 | 4.033 | 1.25 | air | asphere |
| 9 | 15.621 | 1.14 | 2.103 / 18.05 | element 4, asphere |
| 10 | -299.752 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 6.392 | 3.09 | 1.61881 / 63.85 | element 5, asphere |
| 13 | -12.55 | 2.31 | air | asphere |
| 14 | 64.852 | 0.4 | 2.001 / 29.13 | element 6 |
| 15 | 4.55 | 3.43 | 1.48749 / 70.23 | element 7 |
| 16 | -7.461 | d16 | air |  |
| 17 | -12.468 | 0.4 | 1.7859 / 44.2 | element 8 |
| 18 | 8.86 | d18 | air |  |
| 19 | 10.575 | 3 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -8.065 | 1.98 | air | asphere |
| 21 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.50197E-04 | -8.51991E-07 | 1.09609E-08 | -3.86917E-10 |
| 6 | 0 | 1.98782E-04 | -4.19557E-07 | 0 | 0 |
| 7 | 0 | -1.8387E-03 | 9.71472E-05 | -7.12997E-06 | 2.11448E-07 |
| 8 | 0 | -3.2137E-03 | 3.1112E-05 | -1.24058E-05 | -1.65452E-08 |
| 9 | 0 | -7.98548E-04 | 6.00564E-06 | 3.50746E-07 | -7.7067E-08 |
| 10 | 0 | -1.26595E-03 | 9.71283E-08 | -9.28803E-09 | 0 |
| 12 | 0 | -3.65084E-04 | 4.50026E-06 | 0 | 0 |
| 13 | 0 | 8.45812E-04 | -2.79446E-06 | 5.9594E-07 | 0 |
| 19 | 0 | 8.47209E-04 | -2.16855E-05 | -1.2099E-07 | 0 |
| 20 | 0 | 2.82969E-03 | -6.1124E-05 | 1.16675E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.085 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.37 | mm | 0.0335 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.83 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.595 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
