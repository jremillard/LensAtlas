# Zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.52 to 4.84

- lens: US8243183B2/example-7
- source: US8243183B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.52 to 4.84
- half_field_deg: 40.09 to 8.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.52 to 4.84, with a half field
of 40.09 to 8.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.52 | 40.085 | 0.61 | 8.71 | 8.19 | 2.79 | 2.43 |
| 2 | 11.7 | 4.78 | 17.325 | 6.43 | 2.89 | 5.23 | 6.08 | 2.1 |
| 3 | 23.87 | 4.84 | 8.93 | 9.02 | 0.29 | 0.42 | 10.79 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.899 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 7.589 | 3.01 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 21.083 | 2.76 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -11.996 | d6 | air | asphere |
| 7 | -14.449 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 26.049 | 0.35 | air | asphere |
| 9 | -6223.286 | 1.38 | 1.92286 / 20.88 | element 4 |
| 10 | -10.824 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 96.344 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.046 | 3.1 | 1.497 / 81.54 | element 6, asphere |
| 14 | -17.108 | 0.1 | air | asphere |
| 15 | 10.918 | 2.8 | 1.497 / 81.54 | element 7 |
| 16 | -9.727 | 0.25 | air |  |
| 17 | -9.954 | 0.5 | 1.7859 / 44.2 | element 8 |
| 18 | -21.345 | 0.1 | air |  |
| 19 | 12.669 | 2.05 | 1.76182 / 26.52 | element 9 |
| 20 | -7.446 | 0.48 | 2.00069 / 25.46 | element 10 |
| 21 | 4.4 | d21 | air |  |
| 22 | -9085.208 | 1.84 | 1.51633 / 64.14 | element 11 |
| 23 | -10.242 | d23 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.65 | -7.23509E-05 | 4.83028E-07 | -1.10382E-08 | -7.12765E-10 |
| 6 | 0.516 | 5.96254E-05 | 5.61292E-07 | 6.55934E-09 | -7.55825E-10 |
| 7 | -0.007 | -2.34549E-04 | 1.82817E-05 | -6.15815E-07 | 1.54272E-09 |
| 8 | -21.56 | -2.25555E-04 | 2.1853E-05 | -8.00407E-07 | -1.78416E-09 |
| 13 | -0.329 | -2.24749E-04 | 2.47317E-06 | 2.85706E-07 | -1.67273E-08 |
| 14 | 3.862 | 4.59557E-04 | 3.78736E-06 | 3.55172E-07 | -1.39226E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.96 | mm | 0.0158 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.085 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
