# Zoom lens, 9 elements, 5.06 to 22.06 mm, f/3.42 to 6.1

- lens: US8279531B2/table-11
- source: US8279531B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 22.06
- f_number: 3.42 to 6.1
- half_field_deg: 40.1 to 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 7 aspheric surfaces. The focal length is 5.06 to 22.06 mm at f/3.42 to 6.1,
with a half field of 40.1 to 9.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.42015 | 40.1023 | 17.0557 | 3.6 | 2.6 | 0.378154 |
| 2 | 10.9688 | 5.33715 | 19.5124 | 8.0561 | 5.5359 | 9.6637 | 0.364351 |
| 3 | 22.0602 | 6.09987 | 9.6954 | 0.9 | 12.7897 | 9.566 | 0.378749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.169 | 0.5 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 8.8428 | 2.4 | air | asphere |
| 3 | infinity | 8.2 | 1.90366 / 31.3 |  |
| 4 | infinity | 1.659 | air |  |
| 5 | -8.8132 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | 46.5279 | 1.388 | 1.84666 / 23.8 | element 3 |
| 7 | -19.5211 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 7.4488 | 3.6334 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -27.3694 | 0.3578 | air |  |
| 11 | 11.7426 | 2.1168 | 1.497 / 81.6 | element 5 |
| 12 | -13.2145 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 11.1957 | 0.4213 | air |  |
| 14 | 12.6419 | 1.7954 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -15.8039 | d15 | air |  |
| 16 | -22.3387 | 1 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 6.8807 | d17 | air |  |
| 18 | 11.221 | 3.2726 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -17.0894 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.01669E-04 | 6.67457E-06 | -5.20404E-08 | 0 |
| 2 | 0 | -2.01288E-04 | 4.19898E-06 | 1.75627E-07 | -2.12548E-09 |
| 9 | 0.431402 | -2.47963E-04 | -8.89222E-06 | 2.13615E-07 | -9.80776E-09 |
| 14 | 0 | -7.68546E-04 | -2.3554E-06 | -4.09337E-07 | 0 |
| 16 | 0 | 1.09701E-04 | 1.20136E-05 | -1.27262E-06 | 0 |
| 18 | 0 | 2.3003E-04 | 7.2881E-07 | -2.881E-07 | 0 |
| 19 | 0 | 7.77861E-04 | -2.13214E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37823 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1023 deg, position 1 | 3.73 | mm | 0.0746 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.9688 | mm | 0.0439 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36451 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 22.0602 | mm | 0.0882 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37897 | mm | 0.011 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
