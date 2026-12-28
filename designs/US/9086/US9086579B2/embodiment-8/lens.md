# Zoom lens, 6 elements, 6.002 to 22.293 mm, f/3.11 to 6.8

- lens: US9086579B2/embodiment-8
- source: US9086579B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.002 to 22.293
- f_number: 3.11 to 6.8
- half_field_deg: 32.58 to 10.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 6 elements and 6 aspheric surfaces. The focal length is
6.002 to 22.293 mm at f/3.11 to 6.8, with a half field of 32.58 to 10.04 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.0016 | 3.10505 | 32.5816 | 13.3496 | 3.6863 | 4.014 | 0.410068 |
| 2 | 11.4802 | 4.45564 | 19.0026 | 5.7712 | 10.0043 | 2.8245 | 0.379119 |
| 3 | 22.2933 | 6.80298 | 10.0426 | 0.8687 | 19.2427 | 2.9576 | 0.439133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2000 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 6.0425 | 1.2 | air |  |
| 3 | 7.5862 | 1.6267 | 1.6069 / 27 | element 2, asphere |
| 4 | 17.439 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.1333 | 2.1187 | 1.883 / 40.8 | element 3 |
| 7 | -9.2255 | 0.8961 | 1.78472 / 25.7 | element 4 |
| 8 | 5.8614 | 0.3752 | air |  |
| 9 | 3.9068 | 0.8 | 1.52996 / 55.8 | element 5, asphere |
| 10 | 4.0809 | d10 | air | asphere |
| 11 | 482.8647 | 1.6733 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -10.2713 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.384E-04 | 1.71303E-05 | -5.54893E-06 | 7.87052E-07 | -6.73767E-08 | 2.9188E-09 | -4.91493E-11 |
| 4 | 0 | -3.90787E-04 | -7.67537E-06 | -8.52023E-07 | 2.35459E-08 | 4.02422E-11 | 0 | 0 |
| 9 | 0 | 6.69846E-04 | -6.79852E-04 | -8.09526E-05 | 3.38044E-05 | -6.0983E-06 | 0 | 0 |
| 10 | 0 | 6.26912E-03 | -8.32267E-04 | 8.91364E-05 | -2.13792E-05 | 0 | 0 | 0 |
| 11 | 0 | -7.32515E-05 | 2.79056E-05 | 3.38574E-06 | -2.1214E-07 | 3.63755E-09 | 0 | 0 |
| 12 | 0 | 2.92013E-04 | -1.28032E-05 | 6.67886E-06 | -3.12278E-07 | 4.49423E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0016 | mm | 0.024 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41004 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.5816 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 11.4802 | mm | 0.0459 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37908 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 22.2933 | mm | 0.0892 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.43904 | mm | 0.0111 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
