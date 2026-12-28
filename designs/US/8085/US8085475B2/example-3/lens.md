# Zoom lens, 15 elements, 7.201 to 13.603 mm, f/4.04 to 4.14

- lens: US8085475B2/example-3
- source: US8085475B2
- example: Numerical Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.201 to 13.603
- f_number: 4.04 to 4.14
- half_field_deg: 58.93 to 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 2 aspheric surfaces. The focal length is 7.201
to 13.603 mm at f/4.04 to 4.14, with a half field of 58.93 to 37.3 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2009 | 4.03569 | 58.9271 | 18.026 | 1.7982 | 2.4078 | 4.9978 | 15.382691 |
| 2 | 9.9186 | 3.88161 | 47.9004 | 8.4931 | 2.1728 | 1.7 | 11.2027 | 15.381073 |
| 3 | 13.603 | 4.1387 | 37.3032 | 1.446 | 1.671 | 1.7108 | 18.176 | 15.385879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.4478 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 18.875 | 7.3489 | air |  |
| 3 | 27.7575 | 1.9278 | 1.8042 / 46.5 | element 2 |
| 4 | 16.4288 | 3.2684 | air |  |
| 5 | 19.6 | 1.55 | 1.8047 / 41 | element 3 |
| 6 | 10.8997 | 7.7233 | air | asphere |
| 7 | -225.1144 | 1.8931 | 1.497 / 81.6 | element 4 |
| 8 | 16.3206 | 3.9917 | 1.8061 / 33.3 | element 5 |
| 9 | 57.9991 | d9 | air |  |
| 10 | 18.8477 | 0.7 | 1.72342 / 38 | element 6 |
| 11 | 6.2304 | 2.3685 | 1.684 / 31.3 | element 7 |
| 12 | 115.5449 | 1.707 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 0.7 | 1.84666 / 23.8 | element 8 |
| 15 | 13.7124 | 4.7804 | 1.51823 / 59 | element 9 |
| 16 | -15.0169 | 1.1369 | air |  |
| 17 | -8.8294 | 0.8 | 1.5168 / 64.2 | element 10 |
| 18 | 104.2775 | 3.148 | 1.497 / 81.6 | element 11 |
| 19 | -12.2186 | 0.2 | air |  |
| 20 | 33.4576 | 3.2883 | 1.497 / 81.6 | element 12 |
| 21 | -21.1235 | d21 | air |  |
| 22 | 30.9438 | 1 | 1.58144 / 40.9 | element 13 |
| 23 | 19.5296 | d23 | air |  |
| 24 | -73.9142 | 1 | 1.80518 / 25.5 | element 14 |
| 25 | 123.3443 | 3.4137 | 1.525 / 70.3 | element 15 |
| 26 | -19.502 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.549068 | -1.42254E-05 | -1.04715E-07 | -1.46986E-10 | 3.11013E-12 | -2.87242E-14 |
| 26 | 0 | 8.232E-05 | -7.52604E-08 | 6.50947E-09 | -9.16057E-11 | 4.80195E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2009 | mm | 0.0288 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.38273 | mm | 0.0615 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.9271 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.9186 | mm | 0.0397 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.38116 | mm | 0.0615 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 13.603 | mm | 0.0544 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.38602 | mm | 0.0615 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
