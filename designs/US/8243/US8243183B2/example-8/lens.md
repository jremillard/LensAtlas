# Zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.48 to 4.89

- lens: US8243183B2/example-8
- source: US8243183B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.48 to 4.89
- half_field_deg: 40.02 to 8.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.48 to 4.89, with a half field
of 40.02 to 8.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.48 | 40.02 | 1.02 | 8.1 | 8.05 | 2.79 | 2.85 |
| 2 | 11.7 | 4.75 | 17.325 | 6.65 | 2.47 | 5.13 | 6.46 | 2.1 |
| 3 | 23.87 | 4.89 | 8.95 | 9.02 | 0.1 | 0.2 | 11.29 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.144 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 8.211 | 2.83 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.926 | 2.66 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -12.034 | d6 | air | asphere |
| 7 | -13.618 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 28.649 | 0.67 | air | asphere |
| 9 | 972.267 | 1.4 | 1.92286 / 20.88 | element 4 |
| 10 | -10.789 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 75.186 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.206 | 3.1 | 1.51633 / 64.14 | element 6, asphere |
| 14 | -16.812 | 0.1 | air | asphere |
| 15 | 11.024 | 2.8 | 1.497 / 81.54 | element 7 |
| 16 | -7.261 | 0.5 | 1.7859 / 44.2 | element 8 |
| 17 | -11.533 | 0.1 | air |  |
| 18 | 16.351 | 2.1 | 1.801 / 34.97 | element 9 |
| 19 | -6.815 | 0.48 | 2.0033 / 28.27 | element 10 |
| 20 | 4.383 | d20 | air |  |
| 21 | -45.324 | 1.66 | 1.51633 / 64.14 | element 11 |
| 22 | -9.64 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.809 | -7.8268E-05 | -4.83356E-08 | 1.88799E-08 | -1.01721E-09 |
| 6 | -0.021 | 5.5014E-05 | -2.67889E-07 | 3.87895E-08 | -1.19515E-09 |
| 7 | 1.122 | -2.30591E-04 | 1.51962E-05 | 2.20702E-07 | -3.04578E-08 |
| 8 | -21.804 | -3.2433E-04 | 1.24274E-05 | 8.96529E-07 | -6.84697E-08 |
| 13 | -0.167 | -2.10811E-04 | 4.64654E-06 | 3.202E-07 | 0 |
| 14 | -0.083 | 5.20986E-04 | 1.92229E-06 | 5.56624E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.38 | mm | 0.0175 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.02 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
