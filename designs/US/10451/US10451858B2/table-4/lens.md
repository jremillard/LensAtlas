# Zoom lens, 13 elements, 10.3 to 48.5 mm, f/3.65 to 5.72

- lens: US10451858B2/table-4
- source: US10451858B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 48.5
- f_number: 3.65 to 5.72
- half_field_deg: 43.23 to 9.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 13 elements and 3 aspheric surfaces. The focal length
is 10.3 to 48.5 mm at f/3.65 to 5.72, with a half field of 43.23 to 9.34 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.65 | 43.22847 | 2.09904 | 14.54727 | 4.62522 | 13.516777 |
| 2 | 35 | 5.61 | 12.93946 | 21.23006 | 2.9947 | 4.29125 | 29.967724 |
| 3 | 48.5 | 5.72 | 9.34123 | 29.53997 | 1.8 | 4.59848 | 30.856359 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.5097 | 1 | 1.7552 / 27.57 | element 1 |
| 2 | 36.9718 | 5.6271 | 1.58913 / 61.22 | element 2 |
| 3 | 167.7984 | 0.1 | air |  |
| 4 | 42.4933 | 4.6381 | 1.6968 / 55.52 | element 3 |
| 5 | 206.8356 | d5 | air |  |
| 6 | -873.2108 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 7.8543 | 3.6373 | air |  |
| 8 | -26.1695 | 1 | 1.6968 / 55.52 | element 5, asphere |
| 9 | 27.7405 | 0.5875 | air |  |
| 10 | 15.7767 | 2.722 | 1.7552 / 27.57 | element 6 |
| 11 | -33.7553 | 0.6 | 1.795 / 45.31 | element 7 |
| 12 | 131.6242 | d12 | air |  |
| 13 | 16.5456 | 1.4427 | 1.58887 / 61.13 | element 8, asphere |
| 14 | 214.1576 | d14 | air |  |
| 15 | infinity | 1.8 | air | stop |
| 16 | 10.9743 | 1 | 1.8044 / 39.61 | element 9 |
| 17 | 6.8392 | 2.4312 | 1.49782 / 82.57 | element 10 |
| 18 | -31.7167 | 1.8 | air |  |
| 19 | 12.8502 | 1.7243 | 1.5168 / 63.88 | element 11 |
| 20 | -34.8585 | 2.1512 | 1.85108 / 40.12 | element 12 |
| 21 | 10.5402 | 5.0997 | air | asphere |
| 22 | 17.8216 | 2 | 1.54814 / 45.51 | element 13 |
| 23 | -380.516 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 9.05226E-06 | -3.64342E-07 | 1.6434E-08 | -2.40084E-10 | 2.6288E-12 |
| 13 | 0 | -3.32881E-05 | -5.73267E-07 | 1.34421E-08 | 0 | 0 |
| 21 | 0 | 4.3646E-05 | -1.73977E-06 | -8.65204E-08 | 4.98963E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.51683 | mm | 0.0541 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.22847 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.96775 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.93946 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.85637 | mm | 0.123 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.34123 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
