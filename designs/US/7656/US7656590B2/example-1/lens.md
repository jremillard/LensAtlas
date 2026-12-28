# Zoom lens, 7 elements, 7.71 to 22.1 mm, f/2.88 to 5.49

- lens: US7656590B2/example-1
- source: US7656590B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.71 to 22.1
- f_number: 2.88 to 5.49
- half_field_deg: 31.75 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 7.71 to 22.1 mm at f/2.88 to 5.49, with a half
field of 31.75 to 11.7 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7.71 | 2.88 | 31.755 | 15.26 | 1 | 2.76 | 3.76 |
| 2 | 10.35 | 3.4 | 23.96 | 10.54 | 5.1 | 1.65 | 3.13 |
| 3 | 13.4 | 3.98 | 18.72 | 7.33 | 7.34 | 2.46 | 2.66 |
| 4 | 18.19 | 4.79 | 14.02 | 3.74 | 10.76 | 2.82 | 2.49 |
| 5 | 22.1 | 5.49 | 11.695 | 2.18 | 12.11 | 4.55 | 2.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.981 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 37.532 | 0.7 | 1.63494 / 23.22 | element 2, asphere |
| 3 | -210.729 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 4.871 | 1.5 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -86.685 | 0.15 | air | asphere |
| 7 | 13.016 | 1.08 | 1.883 / 40.76 | element 4 |
| 8 | 457.725 | 0.51 | 1.80518 / 25.42 | element 5 |
| 9 | 3.309 | d9 | air |  |
| 10 | 50.796 | 0.8 | 1.52542 / 55.78 | element 6 |
| 11 | 23.127 | d11 | air | asphere |
| 12 | 30.869 | 2.6 | 1.58313 / 59.38 | element 7 |
| 13 | -9.13 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.696 | 8.15954E-04 | -9.02964E-06 | 7.06618E-08 | 1.64985E-10 |
| 2 | -7.816 | 5.9379E-04 | -1.17684E-05 | 0 | 0 |
| 3 | -418.955 | 5.24806E-04 | -3.91612E-06 | -1.24273E-07 | 2.82606E-09 |
| 5 | 0.139 | -6.03643E-04 | -5.3123E-05 | 2.70195E-06 | 0 |
| 6 | 0 | 6.99714E-04 | -7.25503E-05 | 8.68547E-06 | -1.54245E-07 |
| 11 | 0 | -1.32093E-05 | -4.00985E-06 | 1.5693E-07 | -5.79143E-09 |
| 13 | -0.432 | 3.83764E-04 | -7.83432E-06 | 1.38963E-07 | -4.62646E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.71 | mm | 0.0308 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.755 deg, position 1 | 4.55 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.41 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.35 | mm | 0.0414 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.96 deg, position 2 | 4.55 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.78 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.4 | mm | 0.0536 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.72 deg, position 3 | 4.55 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.31 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 18.19 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 14.02 deg, position 4 | 4.55 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 22.1 | mm | 0.0884 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 11.695 deg, position 5 | 4.55 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 3.92 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_1` (calculated 5.36343): the patent means something else, or the number is
  misprinted.
- **Doubtful values** `bf_2` (calculated 4.71864), `bf_3` (calculated 4.22397), `bf_4` (calculated
  4.02375), `bf_5` (calculated 3.76976): printed BF equals the table spaces with plates as
  thickness/index; the paraxial focus of the rounded data is shorter.
- **Doubtful value** `f_5` (calculated 22.2266): rounded spacings give 22.23 for the printed 22.1.
