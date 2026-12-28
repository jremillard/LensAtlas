# Zoom lens, 6 elements, 5.302 to 19.398 mm, f/3.11 to 6.69

- lens: US8885265B2/embodiment-2
- source: US8885265B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.302 to 19.398
- f_number: 3.11 to 6.69
- half_field_deg: 36.88 to 11.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 5.302 to 19.398 mm at f/3.11 to 6.69,
with a half field of 36.88 to 11.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.302 | 3.10958 | 36.8818 | 12.3513 | 3.6513 | 3.3169 | 0.406679 |
| 2 | 10.2004 | 4.39106 | 21.1163 | 4.8337 | 8.7411 | 2.9894 | 0.37181 |
| 3 | 19.3981 | 6.69321 | 11.4396 | 0.6911 | 17.3168 | 3.3117 | 0.305789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.804 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 5.9029 | 1.7513 | air |  |
| 3 | 11.0086 | 1.3487 | 1.6069 / 27 | element 2, asphere |
| 4 | 46.4902 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 6.1666 | 1.2354 | 1.497 / 81.6 | element 3 |
| 7 | -16.3417 | 0.2 | air |  |
| 8 | 4.1953 | 1.1533 | 1.52996 / 55.8 | element 4, asphere |
| 9 | 10.5189 | 0.4826 | air |  |
| 10 | 8.9859 | 0.6 | 1.6069 / 27 | element 5 |
| 11 | 2.8485 | d11 | air | asphere |
| 12 | 128.5591 | 1.659 | 1.52996 / 55.8 | element 6, asphere |
| 13 | -10.754 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.82205E-06 | -4.3068E-05 | 3.4424E-06 | -1.52562E-07 | 5.29615E-09 |
| 4 | 0 | -2.81956E-04 | -6.23817E-05 | 6.01554E-06 | -3.2292E-07 | 9.29765E-09 |
| 8 | 0 | -8.10572E-04 | -1.14167E-04 | -7.69913E-06 | 3.43056E-06 | -6.21132E-07 |
| 11 | 0 | 3.16466E-05 | -1.69018E-04 | -2.59097E-05 | -9.78559E-06 | -9.81571E-13 |
| 12 | 0 | 1.56782E-04 | -6.22995E-05 | 1.66044E-05 | -1.16489E-06 | 2.54479E-08 |
| 13 | 0 | 1.11937E-03 | -2.38359E-04 | 3.37368E-05 | -1.92341E-06 | 3.76901E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.302 | mm | 0.0212 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40676 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8818 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.2004 | mm | 0.0408 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37198 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.3981 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.30618 | mm | 0.0097 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
