# Camera lens, 16 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-1
- source: US9261682B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 16 elements and 5 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.78 degrees.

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
- Half field: 14.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.8625 | 4.385 | 1.48749 / 70.23 | element 1 |
| 2 | -939.1645 | 0.15 | air |  |
| 3 | 73.772 | 5.204 | 1.497 / 81.54 | element 2 |
| 4 | 252.3629 | 0.15 | air |  |
| 5 | 76.4145 | 2.5 | 1.8 / 29.84 | element 3 |
| 6 | 47.9471 | 1.555 | air |  |
| 7 | 49.2297 | 6.796 | 1.497 / 81.54 | element 4 |
| 8 | 315.686 | 1 | air |  |
| 9 | 208.6397 | 5.191 | 1.91082 / 35.25 | element 5 |
| 10 | -42.8331 | 1.6 | 1.697 / 48.52 | element 6 |
| 11 | 25.0886 | 2.709 | 1.92286 / 18.9 | element 7 |
| 12 | 32.7854 | 4.591 | air |  |
| 13 | -36.2846 | 1.5 | 1.83481 / 42.71 | element 8 |
| 14 | 135.2384 | 39.858 | air |  |
| 15 | infinity | 1.25 | air | stop |
| 16 | 29.9169 | 4.096 | 1.7432 / 49.29 | element 9, asphere |
| 17 | -9370.4409 | 3.777 | air | asphere |
| 18 | 39.8922 | 5.573 | 1.43875 / 94.93 | element 10 |
| 19 | -32.629 | 0.15 | air |  |
| 20 | 84.7715 | 1.4 | 1.90366 / 31.32 | element 11 |
| 21 | 18.6481 | 3.264 | air |  |
| 22 | 48.7115 | 3.498 | 1.497 / 81.54 | element 12 |
| 23 | -63.3717 | 0.15 | air |  |
| 24 | 24.4196 | 3.565 | 1.58313 / 59.38 | element 13, asphere |
| 25 | 536.4898 | 2.5 | air | asphere |
| 26 | -128.6809 | 1.2 | 1.7432 / 49.29 | element 14 |
| 27 | 16.0684 | 6.127 | air | asphere |
| 28 | -137.3219 | 1.2 | 1.48749 / 70.23 | element 15 |
| 29 | 63.8881 | 3.179 | air |  |
| 30 | 56.6262 | 4.565 | 1.762 / 40.1 | element 16 |
| 31 | -41.8597 | 25.763 | air |  |
| 32 | infinity | 4 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 9.1265E-06 | 4.0231E-08 | 1.1599E-10 |
| 17 | 0 | 3.2233E-05 | 5.2116E-08 | 1.5473E-10 |
| 24 | 0 | 6.4394E-06 | 1.5321E-08 | 0 |
| 25 | 0 | -1.0054E-05 | -3.1844E-09 | 0 |
| 27 | -0.8643 | 8.3394E-06 | -5.1963E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 29.2 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.775 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
