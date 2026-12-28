# Zoom lens, 6 elements, 6.201 to 18.599 mm, f/3.12 to 5.9

- lens: US8203799B2/example-17
- source: US8203799B2
- example: Example 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.201 to 18.599
- f_number: 3.12 to 5.9
- half_field_deg: 35 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 6 elements and 8 aspheric surfaces.
The focal length is 6.201 to 18.599 mm at f/3.12 to 5.9, with a half field of 35 to 11 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.20135 | 3.1152 | 35 | 1.19259 | 11.57783 | 3.00632 | 4.99264 |
| 2 | 10.73772 | 4.2339 | 19.1 | 4.34702 | 3.84998 | 7.60862 | 4.96494 |
| 3 | 18.59931 | 5.9 | 11 | 1 | 0.3 | 14.44613 | 5.02229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3916 | 0.8 | 1.58313 / 59.38 | element 1 |
| 2 | 14.286 | 2.2 | air |  |
| 3 | infinity | 7 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | -26.9917 | 0.7 | 1.53071 / 55.69 | element 2, asphere |
| 6 | 14.0407 | 0.6 | 1.63387 / 23.38 | element 3, asphere |
| 7 | 23.2719 | d7 | air | asphere |
| 8 | 6.3016 | 1.2 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -19.4608 | 0.1 | air | asphere |
| 10 | infinity | 0.2 | air | stop |
| 11 | 5.5217 | 1.2 | 2.10223 / 16.77 | element 5, asphere |
| 12 | 2.9744 | d12 | air | asphere |
| 13 | -19.2403 | 2.1 | 1.7432 / 49.34 | element 6 |
| 14 | -7.4765 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.39539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | -7.6649E-04 | 3.739E-05 | -5.3476E-07 | 0 |
| 6 | 1.3251 | 4.7769E-04 | -4.0941E-05 | -9.1099E-07 | 1.1856E-07 |
| 7 | -1.2797 | -6.0926E-04 | 3.0893E-05 | -6.113E-08 | 0 |
| 8 | -1.8057 | 9.4518E-04 | -2.3991E-05 | -2.5329E-06 | 0 |
| 9 | -1 | 7.2283E-04 | -7.5368E-05 | 2.5676E-06 | 0 |
| 11 | -0.3348 | -3.2566E-03 | -1.7964E-05 | 1.2113E-05 | 0 |
| 12 | -0.883 | -3.4462E-03 | 1.1323E-04 | 2.2955E-05 | 0 |
| 14 | -1.0476 | 2.7239E-04 | -3.6171E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.20135 | mm | 0.0248 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39539 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.0 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 10.73772 | mm | 0.043 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39323 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.1 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 18.59931 | mm | 0.0744 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38983 | mm | 0.0093 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.0 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
