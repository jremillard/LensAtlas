# Zoom lens, 11 elements, 12.241 to 48.974 mm, f/3.57 to 6.43

- lens: US8711489B2/example-1-1
- source: US8711489B2
- example: Numerical Example 1-1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.241 to 48.974
- f_number: 3.57 to 6.43
- half_field_deg: 44.87 to 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 11 elements and 6 aspheric
surfaces. The focal length is 12.241 to 48.974 mm at f/3.57 to 6.43, with a half field of 44.87 to
12.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 12.241 | 3.57 | 44.865 | 7.9505 | 28.0215 | 2 | 4.3941 |
| 2 | 24.483 | 4.79 | 23.935 | 8.3129 | 12.3494 | 5.3427 | 16.3611 |
| 3 | 48.974 | 6.43 | 12.205 | 5.4557 | 1.6162 | 15.2915 | 20.0028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.39 | 1.95 | 1.788 / 47.37 | element 1 |
| 2 | 16.6323 | 6.37 | air |  |
| 3 | 60 | 1.5 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 16.6012 | 2.63 | air | asphere |
| 5 | 25.4912 | 4.47 | 1.84666 / 23.78 | element 3 |
| 6 | 944.5098 | d6 | air |  |
| 7 | -23.3996 | 1.2 | 1.788 / 47.37 | element 4 |
| 8 | -100 | d8 | air |  |
| 9 | 14.4588 | 4.15 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -33.2321 | 1.07 | air | asphere |
| 11 | infinity | 1 | air | stop |
| 12 | 27.1904 | 2.91 | 1.56732 / 42.82 | element 6 |
| 13 | -135.717 | 0.94 | 1.91082 / 35.25 | element 7 |
| 14 | 10.3769 | 3.96 | 1.497 / 81.54 | element 8 |
| 15 | -19.5832 | d15 | air |  |
| 16 | 108.8658 | 0.86 | 1.7725 / 49.6 | element 9 |
| 17 | 14.0873 | d17 | air |  |
| 18 | -80 | 2.5 | 1.5311 / 55.91 | element 10, asphere |
| 19 | -66.8694 | 3.43 | air | asphere |
| 20 | -80 | 3.4 | 1.7847 / 26.29 | element 11 |
| 21 | -26.1235 | 12.47 | air |  |
| 22 | infinity | 4.08 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.2653E-05 | -1.6312E-07 | 1.8274E-09 | -9.6923E-12 | 1.9376E-14 |
| 4 | 0 | -2.7562E-05 | -2.9674E-07 | 2.1253E-09 | -1.3746E-11 | 2.6063E-14 |
| 9 | 0 | -2.4478E-05 | -7.4257E-07 | 3.0322E-08 | -5.5238E-10 | 4.9598E-12 |
| 10 | 0 | 7.157E-05 | -6.8993E-07 | 2.9439E-08 | -5.7702E-10 | 5.689E-12 |
| 18 | 0 | 8.845E-05 | -2.6679E-06 | 4.235E-08 | -3.7291E-10 | 1.4152E-12 |
| 19 | 0 | 9.6408E-05 | -2.3884E-06 | 3.2859E-08 | -2.5318E-10 | 8.4509E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.241 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.9 | mm | 0.0636 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.865 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.483 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.9 | mm | 0.0636 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.974 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.9 | mm | 0.0636 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
