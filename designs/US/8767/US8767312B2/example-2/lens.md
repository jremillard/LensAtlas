# Zoom lens, 10 elements, 5.41 to 52.1 mm, f/3.92 to 6.03

- lens: US8767312B2/example-2
- source: US8767312B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.41 to 52.1
- f_number: 3.92 to 6.03
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 7 aspheric surfaces. The focal length
is 5.41 to 52.1 mm at f/3.92 to 6.03. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.41 | 3.918 | not given | 0.361 | 15.968 | 7.004 | 3.086 |
| 2 | 16.79 | 5.239 | not given | 5.729 | 5.82 | 6.14 | 9.769 |
| 3 | 52.1 | 6.027 | not given | 11.848 | 0.8 | 14.768 | 5.005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0382 | 0.6899 | 1.94595 / 17.98 | element 1 |
| 2 | 10.6023 | 0.3665 | 1.63387 / 23.38 | element 2 |
| 3 | 11.5697 | 2.8624 | 1.6779 / 55.34 | element 3 |
| 4 | -75793.8403 | d4 | air | asphere |
| 5 | 93.9163 | 0.6363 | 1.883 / 40.76 | element 4 |
| 6 | 5.1552 | 2.1734 | air |  |
| 7 | -41.1036 | 0.6274 | 1.7432 / 49.34 | element 5 |
| 8 | 8.9549 | 0.4048 | air | asphere |
| 9 | 6.7108 | 1.1933 | 1.6298 / 19.2 | element 6, asphere |
| 10 | 54.8892 | d10 | air |  |
| 11 | infinity | -0.35 | air | stop |
| 12 | 5.591 | 1.1695 | 1.51633 / 64.14 | element 7, asphere |
| 13 | -13.7671 | 0.1 | air | asphere |
| 14 | 4.4565 | 1.4788 | 1.6779 / 50.72 | element 8 |
| 15 | 15.3688 | 0.3944 | 2.0033 / 28.27 | element 9 |
| 16 | 3.3863 | d16 | air |  |
| 17 | 12.2879 | 2.0078 | 1.497 / 81.54 | element 10, asphere |
| 18 | -595.0683 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.0554E-05 | 1.98219E-09 | -1.16761E-09 | 1.19838E-11 |
| 8 | 1.028 | -1.31693E-03 | 3.9338E-05 | -1.05662E-06 | 0 |
| 9 | -1.206 | -7.82471E-04 | 4.29259E-05 | -7.87816E-07 | 0 |
| 12 | 0 | -7.35163E-04 | 2.89169E-05 | 0 | 0 |
| 13 | 0 | 2.35783E-04 | 3.97826E-05 | -2.4848E-06 | 4.25092E-07 |
| 17 | 0 | -1.26342E-04 | 2.8527E-06 | -3.03124E-07 | 0 |
| 18 | -4.196 | -7.68705E-06 | -2.9593E-06 | -1.99269E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.41 | mm | 0.0216 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.615 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.79 | mm | 0.0672 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.296 | mm | 0.0452 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.552 | mm | 0.0262 | printed | TABLE-US-00002 or the text next to it |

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
