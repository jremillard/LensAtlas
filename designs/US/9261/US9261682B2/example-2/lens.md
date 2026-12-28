# Camera lens, 16 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-2
- source: US9261682B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 16 elements and 6 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.1379 | 4.079 | 1.48749 / 70.23 | element 1 |
| 2 | -385.1974 | 0.15 | air |  |
| 3 | 57.8744 | 5.093 | 1.497 / 81.54 | element 2 |
| 4 | 133.205 | 0.15 | air |  |
| 5 | 67.9609 | 2.5 | 1.90366 / 31.32 | element 3 |
| 6 | 44.2704 | 1.949 | air |  |
| 7 | 45.7334 | 6.628 | 1.497 / 81.54 | element 4 |
| 8 | 263.9719 | 0.845 | air |  |
| 9 | 128.255 | 5.588 | 1.91082 / 35.25 | element 5 |
| 10 | -47.3 | 1.6 | 1.697 / 48.52 | element 6 |
| 11 | 23.9824 | 2.664 | 1.92286 / 18.9 | element 7 |
| 12 | 30.5465 | 5.39 | air |  |
| 13 | -36.0447 | 1.5 | 1.83481 / 42.71 | element 8 |
| 14 | 119.358 | 40.03 | air |  |
| 15 | infinity | 1.25 | air | stop |
| 16 | 26.4663 | 3.984 | 1.7725 / 49.6 | element 9 |
| 17 | 85.0893 | 2.668 | air |  |
| 18 | 22.5884 | 5.73 | 1.43875 / 94.93 | element 10 |
| 19 | -213.4986 | 0.538 | air |  |
| 20 | 1058.5517 | 1.4 | 1.90366 / 31.32 | element 11 |
| 21 | 23.75 | 3.082 | air |  |
| 22 | 18.1277 | 4.245 | 1.497 / 81.54 | element 12 |
| 23 | 43.4126 | 0.15 | air |  |
| 24 | 18.1696 | 3.319 | 1.58313 / 59.38 | element 13, asphere |
| 25 | -1988.2486 | 2.006 | air | asphere |
| 26 | -178.193 | 1.2 | 1.7432 / 49.29 | element 14, asphere |
| 27 | 15.3626 | 5.835 | air | asphere |
| 28 | 217.1212 | 1.2 | 1.58313 / 59.38 | element 15, asphere |
| 29 | 37.0521 | 3.451 | air | asphere |
| 30 | 43.3556 | 4.912 | 1.8061 / 40.88 | element 16 |
| 31 | -51.7168 | 25.308 | air |  |
| 32 | infinity | 4 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.1539 | -1.7974E-05 | 9.726E-08 | -5.2928E-10 | 8.7249E-12 |
| 25 | 0 | 4.5095E-05 | 3.7225E-08 | 8.2034E-10 | 2.7708E-12 |
| 26 | 0 | -1.1341E-05 | -6.1677E-08 | 3.5886E-09 | -2.9499E-11 |
| 27 | -1.0873 | 3.0008E-06 | 7.934E-08 | 8.476E-10 | -1.0821E-11 |
| 28 | 0 | 1.2835E-05 | -5.628E-09 | 0 | 0 |
| 29 | 1.5494 | 4.4391E-06 | -1.9963E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 28.75 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.765 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
