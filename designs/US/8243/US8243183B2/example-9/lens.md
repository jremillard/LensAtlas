# Zoom lens, 12 elements, 5.07 to 23.87 mm, f/3.57 to 5.3

- lens: US8243183B2/example-9
- source: US8243183B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.57 to 5.3
- half_field_deg: 39.91 to 8.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 12 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.57 to 5.3, with a half field of
39.91 to 8.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 39.915 | 1.25 | 9.04 | 7.9 | 2.79 | 2.43 |
| 2 | 11.7 | 4.63 | 17.32 | 7.44 | 2.84 | 5.36 | 5.66 | 2.1 |
| 3 | 23.87 | 5.3 | 8.965 | 9.66 | 0.63 | 0.33 | 10.59 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.103 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 7.285 | 3.14 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 25.024 | 2.79 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -10.92 | d6 | air | asphere |
| 7 | -11.963 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 91.46 | 0.27 | air | asphere |
| 9 | -56.289 | 1.44 | 1.92286 / 20.88 | element 4 |
| 10 | -8.809 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 96.949 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.308 | 3.1 | 1.51633 / 64.14 | element 6, asphere |
| 14 | -24.594 | 0.1 | air | asphere |
| 15 | 14.834 | 2.8 | 1.497 / 81.54 | element 7 |
| 16 | -6.028 | 0.5 | 1.7859 / 44.2 | element 8 |
| 17 | -11.885 | 0.1 | air |  |
| 18 | 12.456 | 2.05 | 1.76182 / 26.52 | element 9 |
| 19 | -7.727 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 3.962 | 0.6 | air |  |
| 21 | 5.509 | 1.14 | 1.62004 / 36.26 | element 11 |
| 22 | 10.651 | d22 | air |  |
| 23 | -16.253 | 1.31 | 1.51633 / 64.14 | element 12 |
| 24 | -9.085 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.433 | -7.13124E-05 | 1.89271E-07 | 3.31269E-08 | -1.10821E-09 |
| 6 | -0.157 | 2.66448E-05 | -7.73483E-08 | 4.36295E-08 | -1.13984E-09 |
| 7 | -1.031 | -1.68166E-04 | 2.08512E-05 | -9.33647E-07 | -5.68618E-09 |
| 8 | -1 | -2.54673E-04 | 1.98194E-05 | -3.58936E-07 | -4.39942E-08 |
| 13 | -0.404 | -1.67728E-04 | 7.0598E-06 | -2.4427E-07 | 1.15735E-08 |
| 14 | 22.944 | 4.5336E-04 | 9.35103E-06 | -3.89252E-07 | 2.28561E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.96 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.915 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
