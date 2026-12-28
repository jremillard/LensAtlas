# Zoom lens, 18 elements, 10.3 to 145.498 mm, f/4.12 to 5.85

- lens: US10234663B2/example-4
- source: US10234663B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 145.498
- f_number: 4.12 to 5.85
- half_field_deg: 39.5 to 3.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method of manufacturing variable power optical system". It has 18 elements and 4 aspheric surfaces.
The focal length is 10.3 to 145.498 mm at f/4.12 to 5.85, with a half field of 39.5 to 3.03 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.12 | 39.49758 | 2.1 | 22.31334 | 3.17825 | 3.8222 | 1.23135 | 13.949354 |
| 2 | 59.49985 | 5.76 | 7.41063 | 32.37072 | 6.07934 | 4.10045 | 2.9 | 12.66515 | 25.450764 |
| 3 | 145.49848 | 5.85 | 3.03486 | 41.89456 | 2.2 | 1.8 | 5.20045 | 16.54997 | 28.948731 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.6583 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 43.3153 | 8.5924 | 1.49782 / 82.57 | element 2 |
| 3 | -200.5952 | 0.1 | air |  |
| 4 | 41.6932 | 4.9416 | 1.816 / 46.59 | element 3 |
| 5 | 226.2028 | d5 | air |  |
| 6 | 500 | 1 | 1.851348 / 40.1 | element 4, asphere |
| 7 | 9.4698 | 3.7102 | air |  |
| 8 | -51.4849 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 32.3052 | 0.4591 | air |  |
| 10 | 17.6836 | 4.3937 | 1.80809 / 22.74 | element 6 |
| 11 | -11.5727 | 1 | 1.90265 / 35.72 | element 7 |
| 12 | 68.1728 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 23.9084 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 12.054 | 3.5286 | 1.59319 / 67.9 | element 9 |
| 16 | -41.2723 | d16 | air |  |
| 17 | 13.3372 | 7.1262 | 1.816 / 46.59 | element 10 |
| 18 | 23.6925 | 1 | 1.85026 / 32.35 | element 11 |
| 19 | 10.6208 | 2 | air |  |
| 20 | 22.6183 | 3.2312 | 1.5168 / 63.88 | element 12 |
| 21 | -10.6478 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -17.8847 | 1.5 | air |  |
| 23 | 88.9298 | 1 | 1.8061 / 40.73 | element 14, asphere |
| 24 | 14.7135 | 3.267 | air |  |
| 25 | 17.6589 | 5.9445 | 1.56732 / 42.58 | element 15 |
| 26 | -8 | 1 | 1.851348 / 40.1 | element 16 |
| 27 | -23.1716 | d27 | air | asphere |
| 28 | -86.3077 | 1.3257 | 1.49782 / 82.57 | element 17 |
| 29 | -40.437 | 1 | 1.83441 / 37.28 | element 18 |
| 30 | -70 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 10 | 2.16452E-05 | -6.30268E-08 | -2.73814E-09 | 5.05766E-11 | -2.6189E-13 |
| 23 | 0 | -2.28843E-05 | 8.75761E-07 | -2.20702E-08 | 4.21746E-10 | 0 |
| 27 | 0 | -8.32547E-05 | -6.55824E-08 | 1.23463E-09 | -5.63694E-11 | 0 |
| 30 | 0 | 3.80084E-05 | -2.56034E-08 | 4.99788E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.94909 | mm | 0.0558 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.49758 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 59.49985 | mm | 0.238 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.45018 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 145.49848 | mm | 0.582 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.94846 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
