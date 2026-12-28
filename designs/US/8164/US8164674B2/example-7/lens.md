# Zoom lens, 9 elements, 5.052 to 48.617 mm, f/3.4 to 6

- lens: US8164674B2/example-7
- source: US8164674B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.052 to 48.617
- f_number: 3.4 to 6
- half_field_deg: 40.35 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 7 aspheric surfaces. The focal
length is 5.052 to 48.617 mm at f/3.4 to 6, with a half field of 40.35 to 4.49 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.05229 | 3.40153 | 40.35 | 0.3 | 14.06974 | 2.81117 | 3.12073 | 0.38681 |
| 2 | 15.65132 | 5.28247 | 13.71 | 9.64514 | 6.46875 | 11.05626 | 3.10223 | 0.40648 |
| 3 | 48.61681 | 6 | 4.49 | 21.08815 | 1.26274 | 13.86156 | 1.89427 | 0.41649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.3932 | 4.2 | 1.58913 / 61.14 | element 1 |
| 2 | -35.7876 | 0.1 | 1.63387 / 23.38 | element 2 |
| 3 | -98.3276 | d3 | air | asphere |
| 4 | 385.028 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.6547 | 3.0343 | air | asphere |
| 6 | -83.5231 | 1.7176 | 1.94595 / 17.98 | element 4 |
| 7 | -14.0164 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 68.5938 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.7393 | 2.6443 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -20.9923 | 0.101 | air | asphere |
| 12 | 7.1479 | 1.7543 | 1.497 / 81.54 | element 7 |
| 13 | -7.1254 | 0.4187 | 1.62004 / 36.26 | element 8 |
| 14 | 3.2804 | d14 | air |  |
| 15 | 23.5029 | 3.543 | 1.52542 / 55.78 | element 9 |
| 16 | -10.9882 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.9253E-06 | -1.5952E-08 | 1.4159E-10 | -6.5161E-13 | 0 |
| 4 | 0 | -2.1138E-05 | 2.2478E-09 | -2.9813E-08 | 1.7957E-11 | 5.5317E-12 |
| 5 | 0 | 1.7903E-04 | -1.5177E-06 | 1.1439E-06 | -4.2482E-08 | -6.0356E-12 |
| 8 | 0 | -3.5628E-04 | 1.1734E-08 | -6.7191E-07 | 3.2115E-08 | -3.0697E-10 |
| 10 | 0 | -4.8237E-04 | -1.0718E-07 | 9.6535E-06 | -2.4331E-06 | 2.5124E-07 |
| 11 | 0 | 1.0129E-03 | 5.9423E-05 | 1.854E-06 | -3.2889E-07 | 8.6254E-08 |
| 16 | 0 | -2.4381E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05229 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.60108 | mm | 0.0184 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.65132 | mm | 0.0626 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.60225 | mm | 0.0184 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.71 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.61681 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.4043 | mm | 0.0243 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.49 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
