# Zoom lens, 13 elements, 11.45 to 33.532 mm, f/1.86 to 2.95

- lens: US10009524B2/example-4
- source: US10009524B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.45 to 33.532
- f_number: 1.86 to 2.95
- half_field_deg: 41.47 to 16.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device, and camera". It has 13 elements and 7 aspheric surfaces. The focal length is
11.45 to 33.532 mm at f/1.86 to 2.95, with a half field of 41.47 to 16.38 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d13 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.4502 | 1.86315 | 41.4658 | 0.5 | 16.8567 | 10.3 | 1.5 | 2 | 15.2257 | 0.49997 |
| 2 | 19.6005 | 2.50039 | 26.8981 | 6.0744 | 7.9462 | 5.724 | 2.4819 | 13.0676 | 14.8426 | 0.499303 |
| 3 | 33.5325 | 2.94774 | 16.3846 | 14.3152 | 4 | 1.1 | 3.2711 | 28.5509 | 14.0111 | 0.496368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.7766 | 3.1051 | 1.48708 / 70.4 | element 1 |
| 2 | -76.1177 | d2 | air |  |
| 3 | -66.8665 | 1.15 | 1.71621 / 55.1 | element 2, asphere |
| 4 | 16.4285 | d4 | air | asphere |
| 5 | -11.8943 | 0.9 | 1.69692 / 32.2 | element 3, asphere |
| 6 | 17.6999 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 17.6999 | 1.7623 | 1.84503 / 43.1 | element 5 |
| 8 | 51.1304 | 0.01 | air |  |
| 9 | 41.6873 | 1.6296 | 1.99871 / 25.4 | element 6 |
| 10 | -81.9972 | 0.3793 | air | asphere |
| 11 | infinity | 0.3 | air | stop |
| 12 | 73.8762 | 1.9397 | 1.8467 / 23.8 | element 7 |
| 13 | -42.9306 | d13 | air |  |
| 14 | 19.1068 | 3.8251 | 1.497 / 81.6 | element 8 |
| 15 | -32.9874 | 0.2 | air |  |
| 16 | 37.7362 | 2.9331 | 1.7292 / 54.7 | element 9, asphere |
| 17 | -21.2888 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -21.2888 | 0.35 | 1.66637 / 31.4 | element 11 |
| 19 | -250.9679 | d19 | air |  |
| 20 | 278.7113 | 0.35 | 1.80903 / 25.8 | element 12 |
| 21 | 15.0563 | d21 | air |  |
| 22 | 21.1076 | 7 | 1.51845 / 70 | element 13, asphere |
| 23 | -79.4283 | d23 | air | asphere |
| 24 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.06332E-05 | -7.56712E-08 | 4.96782E-10 | -2.45315E-12 | 3.64417E-15 |
| 4 | 0 | -3.06297E-05 | -2.72106E-07 | 1.39527E-09 | -1.27916E-11 | 0 |
| 5 | 0 | -1.2112E-05 | 1.92951E-07 | 4.52482E-09 | -7.79497E-11 | 0 |
| 10 | 0 | 3.4111E-05 | 2.25464E-07 | -5.90529E-10 | -2.18961E-12 | 0 |
| 16 | 0 | -4.2897E-05 | -7.83963E-08 | -4.77595E-10 | 2.82882E-13 | 0 |
| 22 | 0 | 7.10643E-06 | -1.08788E-07 | 5.62687E-10 | -3.42233E-13 | 0 |
| 23 | 0 | 3.61473E-05 | -2.57333E-07 | 1.56356E-09 | -2.6681E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.4502 | mm | 0.0458 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50007 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.4658 deg, position 1 | 8.7 | mm | 0.174 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 19.6005 | mm | 0.0784 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49974 | mm | 0.0098 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 33.5325 | mm | 0.134 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49784 | mm | 0.0168 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
