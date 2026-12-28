# Zoom lens, 11 elements, 5.169 to 49.611 mm, f/3.91 to 6.26

- lens: US8767312B2/example-4
- source: US8767312B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.169 to 49.611
- f_number: 3.91 to 6.26
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 10 aspheric surfaces. The focal
length is 5.169 to 49.611 mm at f/3.91 to 6.26. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.169 | 3.91 | not given | 0.243 | 12.519 | 4.742 | 1.568 |
| 2 | 16.8 | 5.612 | not given | 5.168 | 4.12 | 4.45 | 8.002 |
| 3 | 49.611 | 6.262 | not given | 11.494 | 0.696 | 12.114 | 1.665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9837 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 10.3471 | 0.15 | 1.63494 / 23.22 | element 2 |
| 3 | 10.7059 | 2.4395 | 1.61881 / 63.85 | element 3, asphere |
| 4 | -171.0581 | d4 | air | asphere |
| 5 | 329136.3206 | 0.45 | 2.0033 / 28.27 | element 4 |
| 6 | 6.1657 | 1.4211 | air |  |
| 7 | -42.8104 | 0.4804 | 1.63494 / 23.22 | element 5, asphere |
| 8 | -10.8625 | 0.5 | 1.77377 / 47.18 | element 6 |
| 9 | 7.676 | 0.2 | air | asphere |
| 10 | 6.1392 | 1.3 | 1.6298 / 19.2 | element 7, asphere |
| 11 | 324.1097 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 5.5846 | 1.4 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -14.0167 | 0.0446 | air | asphere |
| 15 | 3.7068 | 2.3942 | 1.51633 / 64.14 | element 9, asphere |
| 16 | 279.7276 | 0.3523 | 2.0033 / 28.27 | element 10 |
| 17 | 2.9742 | d17 | air |  |
| 18 | 8.759 | 1.9227 | 1.58313 / 59.38 | element 11, asphere |
| 19 | 46280 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.87586E-06 | -5.39937E-07 | 0 | 0 |
| 4 | -1 | 3.00789E-05 | -1.93704E-08 | -2.09144E-10 | 0 |
| 7 | 0 | -2.1742E-04 | -8.46972E-06 | 5.72783E-09 | 0 |
| 9 | 0 | -4.1607E-04 | -4.08445E-05 | 0 | 0 |
| 10 | 0 | -6.81102E-04 | -4.38347E-05 | 0 | 0 |
| 13 | -0.178 | 8.10235E-04 | 1.4707E-04 | 6.97154E-06 | 2.84551E-06 |
| 14 | -3.249 | 1.68031E-03 | 1.1633E-04 | 3.00974E-05 | 5.06249E-07 |
| 15 | -0.163 | 3.91452E-04 | -1.93288E-04 | 7.80962E-05 | -1.12898E-05 |
| 18 | 0 | -5.13572E-04 | 1.23209E-05 | -2.56619E-07 | 0 |
| 19 | 0 | -5.4248E-04 | 3.3489E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.169 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.093 | mm | 0.0124 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16.8 | mm | 0.0672 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.557 | mm | 0.0382 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 49.611 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.19 | mm | 0.0248 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 3.83 mm at position 1: no field angle is given for it.
- Image height 3.83 mm at position 2: no field angle is given for it.
- Image height 3.83 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
