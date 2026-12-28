# Zoom lens, 8 elements, 5.143 to 29.042 mm, f/3.17 to 5.56

- lens: US8325424B2/table-23
- source: US8325424B2
- example: Table 23, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.143 to 29.042
- f_number: 3.17 to 5.56
- half_field_deg: 39.94 to 7.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.143 to 29.042 mm at f/3.17 to 5.56,
with a half field of 39.94 to 7.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1434 | 3.16726 | 39.9424 | 0.5 | 15.7039 | 3.8122 | 4.4189 | 0.494344 |
| 2 | 12.2384 | 3.84698 | 17.6011 | 9.9099 | 5.4929 | 6.0562 | 5.8852 | 0.507741 |
| 3 | 29.0417 | 5.55779 | 7.5082 | 17.8974 | 1.45 | 16.2028 | 2.7792 | 0.49953 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.24654 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 19.47359 | 2.9 | 1.7725 / 49.6 | element 2 |
| 3 | 109.6885 | d3 | air |  |
| 4 | -124.5321 | 0.95 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.25923 | 1.7565 | air | asphere |
| 6 | 8.20781 | 1.7 | 2.14422 / 17.5 | element 4 |
| 7 | 12.83109 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.65332 | 2.45 | 1.80139 / 45.4 | element 5, asphere |
| 10 | 14.95742 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 4.24062 | 0.48 | air |  |
| 12 | 13.11167 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -19.3414 | d13 | air |  |
| 14 | 18.34229 | 1.7 | 1.8208 / 42.7 | element 8, asphere |
| 15 | -317.8859 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.07024E-04 | -1.68199E-06 | 1.05423E-08 | 0 |
| 5 | -2.21584 | 1.55616E-03 | -1.26061E-05 | 2.01423E-07 | -1.53348E-09 |
| 9 | -0.425982 | -7.34038E-06 | 2.29644E-05 | -6.67959E-06 | 7.69046E-07 |
| 14 | 0 | 5.76025E-05 | 1.05741E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1434 | mm | 0.0206 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49444 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9424 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 12.2384 | mm | 0.049 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50779 | mm | 0.00612 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.6011 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 29.0417 | mm | 0.116 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49981 | mm | 0.0145 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.5082 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
