# Zoom lens, 15 elements, 8.29 to 17.4 mm, f/2.9 to 4

- lens: US10338361B2/example-2
- source: US10338361B2
- example: Practical Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.29 to 17.4
- f_number: 2.9 to 4
- half_field_deg: 53.06 to 31.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, imaging apparatus, and camera system". It has 15 elements and 6 aspheric surfaces. The focal
length is 8.29 to 17.4 mm at f/2.9 to 4, with a half field of 53.06 to 31.63 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.2899 | 2.90024 | 53.058 | 23.2565 | 1.5 | 8.4481 | 1.0035 | 13.797584 |
| 2 | 11.4898 | 3.60083 | 42.6626 | 11.6486 | 3.8672 | 6.084 | 3.7871 | 13.797455 |
| 3 | 17.3997 | 4.0006 | 31.627 | 1.976 | 7.4509 | 2.4981 | 9.9306 | 13.796894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.3219 | 1.2 | 1.8061 / 33.3 | element 1 |
| 2 | 17.3471 | 3.4647 | air |  |
| 3 | 15.8872 | 1.5 | 1.66955 / 55.4 | element 2, asphere |
| 4 | 9.1697 | 9.283 | air | asphere |
| 5 | -60.1249 | 0.7 | 1.497 / 81.6 | element 3 |
| 6 | 15.7073 | 0.9284 | air |  |
| 7 | 17.41 | 7 | 1.834 / 37.3 | element 4 |
| 8 | 54.0406 | d8 | air |  |
| 9 | -92.8177 | 2.1579 | 1.80998 / 40.9 | element 5, asphere |
| 10 | -24.0578 | 1.4431 | air | asphere |
| 11 | infinity | 1.9304 | air | stop |
| 12 | -100.3312 | 4.1513 | 1.84666 / 23.8 | element 6 |
| 13 | -8.2798 | 0.5 | 2.001 / 29.1 | element 7 |
| 14 | 17.8991 | 2.7322 | 1.66998 / 39.2 | element 8 |
| 15 | -20.7226 | 0.3 | air |  |
| 16 | 43.6835 | 3.4113 | 1.497 / 81.6 | element 9 |
| 17 | -12.4247 | d17 | air |  |
| 18 | -150.192 | 2.2206 | 1.94595 / 18 | element 10 |
| 19 | -16.3995 | 0.7 | 1.84666 / 23.8 | element 11 |
| 20 | 27.1799 | d20 | air |  |
| 21 | 28.6586 | 3.792 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -17.9075 | 1.0176 | air | asphere |
| 23 | -31.3772 | 0.5 | 1.84666 / 23.8 | element 13 |
| 24 | 11.7645 | 3.0771 | 1.62041 / 60.3 | element 14 |
| 25 | 34.3329 | d25 | air |  |
| 26 | 38.1778 | 2.5522 | 1.94595 / 18 | element 15 |
| 27 | -468.8233 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -3.22406 | 9.62901E-05 | -1.09395E-06 | 7.26659E-09 | -2.73565E-11 | 4.27081E-14 |
| 4 | -0.559666 | -9.80031E-06 | -1.57644E-06 | 8.681E-09 | -3.34196E-11 | 0 |
| 9 | 0 | -1.08456E-05 | 2.28455E-06 | 3.00895E-08 | 2.08854E-11 | 0 |
| 10 | 0 | 6.74198E-05 | 2.36085E-06 | 2.17392E-08 | 4.28066E-10 | 0 |
| 21 | 0 | -5.28314E-06 | 1.58289E-08 | 1.1555E-09 | -1.642E-11 | 0 |
| 22 | 0 | 7.58409E-05 | -1.29333E-07 | 1.84938E-09 | -2.08114E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2899 | mm | 0.0332 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.79837 | mm | 0.0552 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.058 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.4898 | mm | 0.046 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.79831 | mm | 0.0552 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.3997 | mm | 0.0696 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.79791 | mm | 0.0552 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
