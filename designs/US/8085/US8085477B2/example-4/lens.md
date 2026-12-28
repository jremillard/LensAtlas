# Zoom lens, 6 elements, 3.208 to 8.498 mm, f/2.8 to 4.96

- lens: US8085477B2/example-4
- source: US8085477B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.208 to 8.498
- f_number: 2.8 to 4.96
- half_field_deg: 38.6 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 6 elements and 8 aspheric surfaces. The focal length
is 3.208 to 8.498 mm at f/2.8 to 4.96, with a half field of 38.6 to 14.55 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.20817 | 2.8 | 38.6 | 4.40441 | 0.70238 | 2.34699 | 0.31908 |
| 2 | 5.20791 | 3.571 | 23.3 | 1.99042 | 3.3289 | 1.76365 | 0.31892 |
| 3 | 8.49756 | 4.9593 | 14.55 | 0.49719 | 6.38409 | 0.79712 | 0.31949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6772 | 0.6 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 2.6296 | 0.5 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 3.0916 | d3 | air | asphere |
| 4 | infinity | -0.0962 | air | stop |
| 5 | 2.4133 | 0.6892 | 1.63259 / 23.27 | element 3, asphere |
| 6 | 1.2886 | 0.2054 | air | asphere |
| 7 | 1.8724 | 0.8301 | 1.53071 / 55.69 | element 4, asphere |
| 8 | -3.6942 | d8 | air | asphere |
| 9 | -6.5652 | 1 | 1.53071 / 55.69 | element 5 |
| 10 | -2.3968 | d10 | air | asphere |
| 11 | -2.5139 | 0.4 | 1.53071 / 55.69 | element 6, conic |
| 12 | 1943.1013 | 0.2 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.0072 | -8.4176E-03 | 6.0152E-04 | -9.5239E-06 |
| 2 | -0.2123 | 5.9345E-03 | -6.9656E-03 | 8.9529E-04 |
| 3 | -0.0963 | -1.5661E-02 | -6.1079E-04 | 2.5551E-04 |
| 5 | -3.0798 | -5.8494E-02 | -1.3279E-03 | 0 |
| 6 | 0 | -2.0496E-01 | -4.6932E-03 | -3.5456E-02 |
| 7 | -0.3207 | -5.2269E-02 | 1.946E-02 | -4.1231E-02 |
| 8 | -0.0871 | 7.0844E-03 | 3.6181E-02 | -2.366E-02 |
| 10 | -2.4635 | -4.7892E-03 | 1.7045E-04 | -9.9897E-06 |
| 11 | -1.839 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.20817 | mm | 0.0128 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31908 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.20791 | mm | 0.0208 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.31892 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 8.49756 | mm | 0.034 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.31949 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
