# Zoom lens, 12 elements, 8.16 to 24.5 mm, f/4.08

- lens: US11221463B2/example-9
- source: US11221463B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 24.5
- f_number: 4.08
- half_field_deg: 57.21 to 23.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 8 aspheric surfaces. The focal length is 8.16 to 24.5 mm at f/4.08,
with a half field of 57.21 to 23.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d18 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.21 | 25.74 | 28.73 | 2 |
| 2 | 14.14 | 4.08 | 38.715 | 8.67 | 15.86 | 15.37 |
| 3 | 24.5 | 4.08 | 23.86 | 2 | 4.79 | 35.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.089 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 17.65 | 5 | air |  |
| 3 | 33.81 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 13.943 | 10.84 | air | asphere |
| 5 | -30.694 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 37.681 | 4.7 | 1.883 / 40.76 | element 4 |
| 7 | -141.997 | d7 | air |  |
| 8 | 46.997 | 2.59 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 978.999 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.422 | 8.18 | 1.497 / 81.54 | element 6, asphere |
| 12 | -36.365 | 1.53 | air | asphere |
| 13 | 145.373 | 3.81 | 1.54072 / 47.23 | element 7 |
| 14 | -11.16 | 0.9 | 1.816 / 46.62 | element 8 |
| 15 | 13.886 | 6.36 | 1.497 / 81.61 | element 9 |
| 16 | -16.582 | 0.3 | air |  |
| 17 | 37.219 | 0.8 | 1.816 / 46.62 | element 10 |
| 18 | 23.131 | d18 | air |  |
| 19 | 124.447 | 4.8 | 1.4971 / 81.56 | element 11, asphere |
| 20 | -22.24 | 1 | air | asphere |
| 21 | -24.187 | 1.5 | 1.90366 / 31.32 | element 12 |
| 22 | -38.662 | 15.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.09903E-05 | -3.99054E-08 | -7.62653E-16 | -1.63243E-13 |
| 4 | -0.822 | 1.11404E-05 | 7.80828E-08 | -1.13114E-09 | 1.2337E-12 |
| 8 | 0 | -6.44544E-06 | 9.3272E-08 | 0 | 0 |
| 9 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 |
| 11 | 0 | -4.96485E-06 | 6.59692E-08 | -5.9962E-10 | 0 |
| 12 | 0 | 3.2339E-05 | -9.37876E-08 | -1.87194E-09 | 0 |
| 19 | 0 | -4.98509E-06 | 0 | 0 | 0 |
| 20 | 0 | 1.4836E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.21 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
