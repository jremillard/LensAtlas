# Zoom lens, 9 elements, 14.489 to 40.534 mm, f/3.64 to 5.82

- lens: US9432586B2/embodiment-4
- source: US9432586B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.489 to 40.534
- f_number: 3.64 to 5.82
- half_field_deg: 40.08 to 14.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 9 elements and 4 aspheric
surfaces. The focal length is 14.489 to 40.534 mm at f/3.64 to 5.82, with a half field of 40.08 to
14.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4894 | 3.6403 | 40.077 | 22.7454 | 1.7859 | 7.2752 | 14.200552 |
| 2 | 24.2343 | 5.40923 | 24.42 | 8.8881 | 4.6095 | 12.6983 | 14.194613 |
| 3 | 40.5337 | 5.8248 | 14.7751 | 0.5 | 8.4459 | 21.3805 | 14.19634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.8721 | 0.8 | 1.8061 / 40.7 | element 1 |
| 2 | 11.5614 | 3.7371 | air |  |
| 3 | 61.3516 | 1.4 | 1.5436 / 56 | element 2, asphere |
| 4 | 22.2829 | 1.3774 | air | asphere |
| 5 | 19.9812 | 1.9699 | 1.84666 / 23.8 | element 3 |
| 6 | 43.8218 | d6 | air |  |
| 7 | 14.5889 | 3.0543 | 1.80755 / 40.9 | element 4, asphere |
| 8 | -62.1798 | 1.7654 | air | asphere |
| 9 | infinity | 2.0464 | air | stop |
| 10 | -26.7639 | 0.5 | 1.8061 / 33.3 | element 5 |
| 11 | 9.6066 | 3.1505 | 1.48749 / 70.4 | element 6 |
| 12 | -12.9934 | 1 | air |  |
| 13 | 31.03 | 1.5 | 1.68223 / 49.7 | element 7 |
| 14 | -311.9428 | d14 | air |  |
| 15 | -45.8668 | 0.6 | 1.6355 / 23.9 | element 8 |
| 16 | 16.9742 | d16 | air |  |
| 17 | 45.4424 | 3.2677 | 1.82692 / 23.3 | element 9 |
| 18 | -84.9412 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -15.9426 | -2.69407E-05 | 8.12089E-07 | -6.33455E-09 | 8.09932E-12 |
| 4 | -3 | -3.56912E-05 | 7.52623E-07 | -8.64942E-09 | 3.97406E-12 |
| 7 | -0.13193 | -2.0856E-05 | 1.86694E-07 | -1.7262E-08 | 0 |
| 8 | 2.56731 | 2.16376E-05 | -5.64323E-08 | -1.60379E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4894 | mm | 0.058 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.20054 | mm | 0.0568 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.077 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 24.2343 | mm | 0.0969 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.19464 | mm | 0.0568 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 40.5337 | mm | 0.162 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.19649 | mm | 0.0568 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
