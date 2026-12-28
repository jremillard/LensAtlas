# Camera lens, 13 elements, 49.001 mm, f/1.47

- lens: US12061376B2/example-2
- source: US12061376B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.001
- f_number: 1.47
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, and image capture device and camera system using the imaging optical system". It has
13 elements and 4 aspheric surfaces. The focal length is 49.001 mm at f/1.47, with a half field of
25.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7988 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.8582 | 8.1957 | 1.92286 / 20.9 | element 1 |
| 2 | 3077.2623 | 1.2536 | air |  |
| 3 | 483.0655 | 1.5 | 1.5168 / 64.2 | element 2 |
| 4 | 27.3169 | 16.8091 | air |  |
| 5 | -29.415 | 4.15 | 1.80755 / 40.9 | element 3, asphere |
| 6 | -43.0052 | 5.3925 | air | asphere |
| 7 | -39.2172 | 7 | 1.72916 / 54.7 | element 4 |
| 8 | -36.0952 | 1.5493 | air |  |
| 9 | 107.0787 | 10.8573 | 1.59282 / 68.6 | element 5 |
| 10 | -56.5395 | 0.3 | air |  |
| 11 | 76.9583 | 9.5866 | 1.59282 / 68.6 | element 6 |
| 12 | -66.3273 | 1.51 | 1.85478 / 24.8 | element 7 |
| 13 | 40.5446 | 3.7382 | air |  |
| 14 | 49.7785 | 10.0352 | 1.83481 / 42.7 | element 8 |
| 15 | -76.52 | 1 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 65.488 | 1.4 | 1.8061 / 33.3 | element 9 |
| 18 | 28.3351 | 19.9887 | air |  |
| 19 | 203.7401 | 5.0078 | 1.94595 / 18 | element 10 |
| 20 | -67.1629 | 2 | air |  |
| 21 | -329.7041 | 1.51 | 1.56732 / 42.8 | element 11 |
| 22 | 49.7035 | 8.9393 | 1.55032 / 75.5 | element 12 |
| 23 | -58.2461 | 6.2568 | air |  |
| 24 | -29.1377 | 2 | 1.68822 / 31.1 | element 13, asphere |
| 25 | -215.5886 | 13.42 | air | asphere |
| 26 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.01785 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.63582E-05 | 4.90963E-09 | -4.42369E-11 | 5.16463E-14 |
| 6 | 0 | 1.77232E-05 | 5.86926E-09 | -3.44143E-11 | 3.24554E-14 |
| 24 | 0 | 1.43195E-05 | 1.87688E-08 | -6.26576E-11 | 8.75135E-14 |
| 25 | 0 | 1.8297E-06 | 1.405E-08 | -4.86998E-11 | 5.83021E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.0013 | mm | 0.196 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.00429 | mm | 0.0245 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.7988 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
