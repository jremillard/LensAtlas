# Zoom lens, 8 elements, 6.119 to 40.029 mm, f/3.24 to 5.67

- lens: US8325425B2/table-2
- source: US8325425B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.119 to 40.029
- f_number: 3.24 to 5.67
- half_field_deg: 34.83 to 5.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.119 to 40.029 mm at f/3.24 to 5.67,
with a half field of 34.83 to 5.39 degrees. The table gives 3 positions.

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
| 1 | 6.1188 | 3.23953 | 34.8313 | 0.6 | 16.561 | 2.3036 | 5.6914 | 0.505894 |
| 2 | 12.9779 | 3.96695 | 16.79 | 4.2068 | 4.8693 | 3.1689 | 8.4528 | 0.51789 |
| 3 | 40.0295 | 5.67089 | 5.3897 | 17.3105 | 1 | 16.2175 | 1.6384 | 0.520989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.20034 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 16.29755 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 139.186 | d3 | air |  |
| 4 | -59.14503 | 1.1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.94383 | 1.3925 | air | asphere |
| 6 | 8.10158 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.39479 | 2.5 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 9.9023 | 0.4 | 1.92286 / 20.9 | element 6 |
| 11 | 3.68214 | 0.5 | air |  |
| 12 | 10.58272 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | -59.81446 | d13 | air |  |
| 14 | 14.64296 | 1.8 | 1.62299 / 58.1 | element 8, asphere |
| 15 | -81.51573 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.61461E-04 | -3.32899E-06 | 4.44142E-08 | -2.25656E-10 |
| 5 | -2.51025 | 1.41935E-03 | -1.36992E-05 | 1.83402E-07 | 1.40309E-09 |
| 9 | -0.430638 | 1.17618E-04 | 2.71101E-05 | -5.66873E-06 | 6.02589E-07 |
| 14 | 0 | 5.90546E-05 | 6.41505E-06 | -3.18335E-07 | 6.30964E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1188 | mm | 0.0245 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50591 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.8313 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.9779 | mm | 0.0519 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51794 | mm | 0.00649 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.79 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.0295 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52121 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.3897 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
