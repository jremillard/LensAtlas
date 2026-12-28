# Camera lens, 15 elements, 23.4 mm, f/1.85

- lens: US12345863B2/example-3
- source: US12345863B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.4
- f_number: 1.85
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 15 elements and 5 aspheric surfaces. The focal length is
23.4 mm at f/1.85, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.4574 | 1.8 | 1.65844 / 50.83 | element 1 |
| 2 | 21.6 | 6.396 | air |  |
| 3 | 38.1 | 1.55 | 1.5168 / 64.13 | element 2 |
| 4 | 23.612 | 0.05 | 1.5138 / 52.97 | element 3 |
| 5 | 19.2059 | 6.142 | air | asphere |
| 6 | 63.1783 | 1.6 | 1.49782 / 82.57 | element 4 |
| 7 | 23.3698 | 6.266 | 1.95 / 29.37 | element 5 |
| 8 | 36.0387 | 3.68884 | air |  |
| 9 | 54.5725 | 3.9 | 1.804 / 46.6 | element 6 |
| 10 | -466.6331 | 6.97027 | air |  |
| 11 | 39.5691 | 5 | 1.95375 / 32.33 | element 7 |
| 12 | -40.6795 | 1.1 | 1.84666 / 23.8 | element 8 |
| 13 | 54.0179 | 4.38 | air |  |
| 14 | infinity | 4.408 | air | stop |
| 15 | -24.1356 | 1.1 | 1.62004 / 36.4 | element 9 |
| 16 | 75.2494 | 0.2 | air |  |
| 17 | 28.7803 | 7.3 | 1.49782 / 82.57 | element 10 |
| 18 | -30.0589 | 0.2 | air |  |
| 19 | 35.1599 | 8.1 | 1.49782 / 82.57 | element 11 |
| 20 | -19.4891 | 1.2 | 1.95375 / 32.33 | element 12 |
| 21 | -97.0841 | 0.2 | air |  |
| 22 | 53.3925 | 4.2 | 1.963 / 24.11 | element 13 |
| 23 | -93.6556 | 7.70512 | air |  |
| 24 | -501.9657 | 1.4 | 1.861 / 37.1 | element 14, asphere |
| 25 | 126.9062 | 7.01357 | air | asphere |
| 26 | -29.3391 | 1.6 | 1.861 / 37.1 | element 15, asphere |
| 27 | -35.7143 | 14.9578 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1 | 4.66669E-07 | -6.88717E-09 | -2.30899E-11 | 5.43815E-14 | -1.92E-16 |
| 24 | 0 | -1.88541E-05 | -8.03342E-08 | 2.03164E-10 | 1.24201E-12 | -1.0143E-14 |
| 25 | 0 | 6.60646E-06 | -1.50187E-07 | 7.59419E-10 | -1.80547E-12 | -2.1528E-15 |
| 26 | 0 | 2.96788E-05 | -5.5423E-07 | 1.09418E-09 | 8.5172E-13 | 3.5278E-16 |
| 27 | 0 | 4.49265E-05 | -4.55643E-07 | 1.1696E-09 | 1.42886E-12 | -5.4944E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.4 | mm | 0.0936 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.958 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, aspheric
  terms.
- Aspheric A10 values printed with a letter l for the digit 1 are read as 1; fB = 28.542 is the
  focal length of group B, the back focus is Bf = 14.958.
