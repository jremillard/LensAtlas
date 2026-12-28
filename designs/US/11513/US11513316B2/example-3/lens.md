# Camera lens, 10 elements, 18.456 mm, f/2.9

- lens: US11513316B2/example-3
- source: US11513316B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.456
- f_number: 2.9
- half_field_deg: 18.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focus
image pickup optical system, and image pickup device and camera system using single focus image
pickup optical system". It has 10 elements and 4 aspheric surfaces. The focal length is 18.456 mm at
f/2.9, with a half field of 18.95 degrees.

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
- Half field: 18.95105 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5048 | 1.6587 | 2.001 / 29.1 | element 1 |
| 2 | 16.0605 | 0.4 | air |  |
| 3 | 9.1135 | 0.6 | 1.69384 / 53.1 | element 2, asphere |
| 4 | 5.7177 | 3.853 | air | asphere |
| 5 | infinity | 2.2075 | air | stop |
| 6 | -58.8092 | 2.5278 | 1.83481 / 42.7 | element 3 |
| 7 | -5.4706 | 0.005 | 1.56732 / 42.8 | element 4 |
| 8 | -5.4706 | 0.45 | 1.84666 / 23.8 | element 5 |
| 9 | -20.1424 | 1.163 | air |  |
| 10 | -8.3145 | 0.5 | 1.69895 / 30 | element 6 |
| 11 | 69.1883 | 0.005 | 1.56732 / 42.8 | element 7 |
| 12 | 69.1883 | 3.4076 | 2.001 / 29.1 | element 8 |
| 13 | -10.7881 | 2.613 | air |  |
| 14 | -33.9521 | 2.3591 | 1.772 / 50 | element 9, asphere |
| 15 | -14.0739 | 1.3 | air | asphere |
| 16 | -18.9964 | 0.65 | 1.80809 / 22.8 | element 10 |
| 17 | -33.4056 | 15.266275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.61457E-04 | 7.00707E-06 | -1.73998E-07 | 1.71888E-09 | 0 | 0 |
| 4 | -0.531488 | 1.8377E-04 | 9.56358E-06 | 2.361E-07 | 4.57222E-09 | 0 | 0 |
| 14 | 0 | -3.34972E-05 | -1.35259E-06 | 4.1871E-08 | -6.42356E-10 | 0 | 0 |
| 15 | -2.04613 | -5.18764E-05 | -2.72762E-07 | -7.09851E-09 | 6.26453E-10 | -1.31377E-11 | 5.97116E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4556 | mm | 0.0738 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.26634 | mm | 0.0611 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
