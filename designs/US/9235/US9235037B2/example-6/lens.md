# Zoom lens, 7 elements, 12.24 to 39.2 mm, f/3.6 to 5.64

- lens: US9235037B2/example-6
- source: US9235037B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 39.2
- f_number: 3.6 to 5.64
- half_field_deg: 45.95 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 11 aspheric surfaces. The focal length is 12.24 to 39.2 mm at f/3.6 to
5.64, with a half field of 45.95 to 15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 12.24 | 3.596 | 45.95 | 21.113 | 1.672 | 7.128 |
| 2 | 21.899 | 4.202 | 25.65 | 8.132 | 6.263 | 10.401 |
| 3 | 39.2 | 5.642 | 15 | 0.981 | 13.071 | 16.879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.488 | 0.8 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 11.867 | 3.936 | air | asphere |
| 3 | 37.343 | 2.186 | 1.92286 / 20.88 | element 2, asphere |
| 4 | 1263.052 | d4 | air | asphere |
| 5 | 11.23 | 2.998 | 1.60224 / 55.05 | element 3, asphere |
| 6 | -40.577 | 1 | air | asphere |
| 7 | infinity | 2.21 | air | stop |
| 8 | 26.346 | 0.4 | 1.8061 / 33.27 | element 4 |
| 9 | 7.205 | 3.368 | 1.497 / 81.54 | element 5 |
| 10 | -43.916 | d10 | air | asphere |
| 11 | 28.133 | 0.5 | 1.80139 / 45.45 | element 6, asphere |
| 12 | 10.777 | d12 | air | asphere |
| 13 | -51.856 | 4.094 | 1.72903 / 54.04 | element 7, asphere |
| 14 | -16.091 | 14.311 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.2661E-05 | -3.8964E-08 | 4.7185E-10 |
| 2 | 0 | -7.5506E-05 | 8.1074E-08 | 0 |
| 3 | 0 | 2.8136E-05 | 5.889E-07 | 0 |
| 4 | 0 | 1.4019E-05 | 4.7514E-07 | 0 |
| 5 | 0 | -6.2463E-05 | 2.8943E-08 | -3.4348E-09 |
| 6 | 0 | 7.5963E-05 | -1.5625E-07 | 0 |
| 10 | 0 | -2.999E-05 | 1.0192E-06 | 0 |
| 11 | 0 | -8E-05 | 0 | 0 |
| 12 | 0 | -3.0829E-05 | -1.3812E-06 | 0 |
| 13 | 0 | 6.2013E-05 | 1.45E-08 | 0 |
| 14 | 0 | 7.6527E-05 | 4.1021E-08 | 6.2359E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.311 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.95 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 21.899 | mm | 0.0876 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.311 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.65 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 39.2 | mm | 0.157 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.311 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.0 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
