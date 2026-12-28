# Zoom lens, 16 elements, 7.096 to 13.8 mm, f/3.58 to 4.38

- lens: US8019211B2/example-3
- source: US8019211B2
- example: Numerical Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.096 to 13.8
- f_number: 3.58 to 4.38
- half_field_deg: 59.22 to 37.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 7.096
to 13.8 mm at f/3.58 to 4.38, with a half field of 59.22 to 37.75 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d10 | d12 | d13 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.0965 | 3.57987 | 59.2169 | 22.4 | 2.74 | 4.952 | 0.5 | 16.064353 |
| 2 | 9.7 | 3.85571 | 48.8961 | 11.2 | 4.1149 | 2.7031 | 1.3753 | 19.492866 |
| 3 | 13.8 | 4.38377 | 37.7541 | 2.2 | 4.2556 | 1.5 | 3.2933 | 23.395009 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.1027 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 18.7246 | 6.6281 | air |  |
| 3 | 33.7235 | 2 | 1.8047 / 41 | element 2, asphere |
| 4 | 17.7551 | 3.0792 | air |  |
| 5 | 21.4976 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 11.94 | 7.6696 | air |  |
| 7 | -70.2252 | 1.5 | 1.72916 / 54.7 | element 4 |
| 8 | 19.8655 | 1.8803 | air | asphere |
| 9 | 39.8018 | 3.1182 | 1.81888 / 28.9 | element 5 |
| 10 | -65.7162 | d10 | air |  |
| 11 | 31.2804 | 1.549 | 1.73511 / 53.9 | element 6 |
| 12 | -97.3143 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 63.3659 | 2.3999 | 1.61763 / 60.5 | element 7 |
| 15 | -11.4725 | 0.7 | 1.81825 / 30.9 | element 8 |
| 16 | 9.3568 | 2.9955 | 1.84666 / 23.8 | element 9 |
| 17 | -25.2881 | 0.2 | air |  |
| 18 | 31.6786 | 3.2033 | 1.50775 / 68.3 | element 10 |
| 19 | -8.8322 | 0.7 | 1.81167 / 33.2 | element 11 |
| 20 | 21.3666 | 0.5858 | air |  |
| 21 | 27.3139 | 3.7305 | 1.56303 / 53.5 | element 12 |
| 22 | -10.9319 | d22 | air |  |
| 23 | -24.8048 | 0.8 | 1.7169 / 35.7 | element 13 |
| 24 | 64.1471 | 0.8332 | air |  |
| 25 | 59.6449 | 1 | 1.8055 / 40.2 | element 14 |
| 26 | 13.8071 | 4.9545 | 1.68606 / 48.2 | element 15 |
| 27 | -14.148 | 0.2 | air |  |
| 28 | -16.2797 | 1.2 | 1.8047 / 41 | element 16 |
| 29 | -41.4074 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.98677E-05 | -6.40986E-08 | 1.57357E-10 | -5.26237E-14 | 0 | 0 |
| 8 | 1.84727 | -4.99906E-05 | -5.14602E-07 | -1.15207E-09 | 3.85257E-11 | -3.69515E-13 | 4.16094E-16 |
| 29 | 0 | 6.21262E-05 | 2.57957E-07 | -3.31437E-09 | 3.05951E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.0965 | mm | 0.0284 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.06284 | mm | 0.0643 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.2169 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.49086 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 13.8 | mm | 0.0552 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.39216 | mm | 0.0936 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
