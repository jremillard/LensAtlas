# Zoom lens, 9 elements, 6.18 to 23.3 mm, f/2.79 to 6.13

- lens: US8218242B2/example-2
- source: US8218242B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 23.3
- f_number: 2.79 to 6.13
- half_field_deg: 39.3 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped with this
zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is 6.18 to 23.3 mm at f/2.79
to 6.13, with a half field of 39.3 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.79 | 39.3 | 20.5184 | 4.0172 | 5.2351 | 1.130368 |
| 2 | 12 | 3.98 | 22.4 | 8.8276 | 13.6062 | 3.5878 | 1.100631 |
| 3 | 23.3 | 6.13 | 11.8 | 2.1085 | 27.9646 | 2.2742 | 1.106694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38 | 1.8 | 1.8061 / 40.77 | element 1, asphere |
| 2 | 8.1016 | 4.9 | air | asphere |
| 3 | -100.137 | 0.9 | 1.72916 / 54.66 | element 2 |
| 4 | 28.0041 | 0.2 | air |  |
| 5 | 15.2655 | 2.2 | 1.808095 / 22.76 | element 3 |
| 6 | 69.4671 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.7056 | 1.7 | 1.49782 / 82.52 | element 4 |
| 9 | 170.1195 | 0.2 | air |  |
| 10 | 5.9598 | 2.1 | 1.6935 / 53.22 | element 5, asphere |
| 11 | 36.256 | 0.7 | 1.68893 / 31.16 | element 6 |
| 12 | 4.5687 | 1.2 | air |  |
| 13 | 23.7051 | 1.5 | 1.49589 / 82.24 | element 7, asphere |
| 14 | 369.7372 | d14 | air |  |
| 15 | 30.2543 | 2.4 | 1.603 / 65.47 | element 8 |
| 16 | -17.5786 | 0.8 | 1.80518 / 25.43 | element 9 |
| 17 | -28.2877 | d17 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | 9E-05 | -1E-07 | 0 | 0 |
| 2 | -0.0904 | 7.2878E-05 | 1.4518E-06 | 0 | 1.7916E-10 |
| 10 | 0 | -4.7969E-05 | 0 | -7.4668E-08 | 0 |
| 13 | 0 | -5.0112E-04 | -1.4933E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
