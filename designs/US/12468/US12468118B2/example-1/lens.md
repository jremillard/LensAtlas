# Wide-angle lens, 15 elements, 9.347 mm, f/1.77

- lens: US12468118B2/example-1
- source: US12468118B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.347
- f_number: 1.77
- half_field_deg: 49.82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 15 elements and 4 aspheric
surfaces. The focal length is 9.347 mm at f/1.77, with a half field of 49.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.8179 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5241 | 1.3 | 1.8042 / 46.5 | element 1 |
| 2 | 11.4951 | 2.8898 | air |  |
| 3 | 10.1831 | 2.5 | 1.5338 / 55.6 | element 2, asphere |
| 4 | 6.6667 | 4.6172 | air | asphere |
| 5 | 20.3566 | 0.8 | 1.497 / 81.6 | element 3 |
| 6 | 9.3296 | 3.3755 | air |  |
| 7 | infinity | 0.7 | 1.59349 / 67 | element 4 |
| 8 | 8.6196 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 8.6196 | 6 | 1.5927 / 35.4 | element 6 |
| 10 | -96.2175 | 1.3482 | air |  |
| 11 | 52.5474 | 2.6593 | 1.75211 / 25 | element 7 |
| 12 | -144.266 | 2.8 | air |  |
| 13 | infinity | 1.9743 | air | stop |
| 14 | 27.9431 | 1 | 2.001 / 29.1 | element 8 |
| 15 | 10.5308 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 10.5308 | 6.1121 | 1.497 / 81.6 | element 10 |
| 17 | -20.1096 | 0.2 | air |  |
| 18 | 26.3044 | 5.2209 | 1.58575 / 59.5 | element 11, asphere |
| 19 | -15.6869 | 1.201 | air | asphere |
| 20 | 41.5013 | 2.2119 | 1.94595 / 18 | element 12 |
| 21 | -187.3904 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -187.3904 | 0.6 | 1.84666 / 23.8 | element 14 |
| 23 | 12.6474 | 5.1035 | air |  |
| 24 | 157.2184 | 2.7252 | 1.62299 / 58.1 | element 15 |
| 25 | -29.5709 | 10.43 | air |  |
| 26 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.413601 | -4.83155E-05 | 9.17529E-08 | -1.33747E-08 | 1.42533E-10 | -5.26229E-13 |
| 4 | -0.748255 | -2.83442E-05 | 9.67121E-07 | -8.90069E-08 | 1.25287E-09 | -6.87122E-12 |
| 18 | 0 | -4.21347E-05 | 1.05188E-08 | -1.99866E-09 | -8.71399E-12 | 9.90029E-14 |
| 19 | 0 | 2.64024E-05 | -4.74134E-07 | -1.82935E-10 | -5.27974E-12 | -8.61303E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.3466 | mm | 0.0374 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.8179 deg | 10 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
