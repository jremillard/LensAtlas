# Zoom lens, 17 elements, 4.28 to 168.87 mm, f/1.65 to 5.6

- lens: US9250426B2/example-2
- source: US9250426B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 168.87
- f_number: 1.65 to 5.6
- half_field_deg: 35.05 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 4.28 to 168.87
mm at f/1.65 to 5.6, with a half field of 35.05 to 1.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 1.65 | 35.05 | 0.69 | 29.25 | 8.06 | 3.78 |
| 2 | 63.65 | 5.13 | 2.7 | 26.25 | 3.68 | 2.56 | 9.28 |
| 3 | 168.87 | 5.6 | 1.02 | 29.74 | 0.2 | 11.23 | 0.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.743 | 1.3 | 1.85478 / 24.8 | element 1 |
| 2 | 39.039 | 5.31 | 1.497 / 81.5 | element 2 |
| 3 | 1082.905 | 0.1 | air |  |
| 4 | 41.036 | 3.37 | 1.497 / 81.5 | element 3 |
| 5 | 155.293 | 0.1 | air |  |
| 6 | 28.575 | 3.23 | 1.57595 / 73.2 | element 4 |
| 7 | 70.577 | d7 | air |  |
| 8 | 107.817 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.284 | 2.86 | air |  |
| 10 | -17.096 | 1.38 | 1.9626 / 17.2 | element 6 |
| 11 | -9.005 | 0.4 | 1.99702 / 30.2 | element 7 |
| 12 | 38.879 | 0.1 | air |  |
| 13 | 17.364 | 2.08 | 1.95906 / 17.5 | element 8 |
| 14 | -21.471 | 0.4 | 1.99947 / 29.7 | element 9 |
| 15 | 64286.794 | d15 | air |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 15.571 | 2.97 | 1.6935 / 53.2 | element 10, asphere |
| 19 | -1612.945 | 0.1 | air | asphere |
| 20 | 25.01 | 1.94 | 1.53826 / 75.9 | element 11 |
| 21 | 357.658 | 0.1 | air |  |
| 22 | 30.103 | 0.6 | 1.98074 / 21.8 | element 12 |
| 23 | 18.142 | d23 | air |  |
| 24 | 28.511 | 1.31 | 1.55332 / 71.7 | element 13, asphere |
| 25 | -105.864 | 0.1 | air |  |
| 26 | 17.838 | 0.5 | 1.95906 / 17.5 | element 14 |
| 27 | 12.863 | 2.69 | 1.497 / 81.5 | element 15 |
| 28 | -25.752 | d28 | air |  |
| 29 | -20.696 | 0.5 | 1.97085 / 33.1 | element 16 |
| 30 | 9.557 | 2.24 | air |  |
| 31 | 16.48 | 1.74 | 1.71139 / 29.5 | element 17 |
| 32 | -14.202 | 0.5 | air |  |
| 33 | infinity | 2.2 | 1.516 / 64.2 |  |
| 34 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -4.05207E-05 | -2.89504E-07 | 1.24205E-09 | -1.81816E-11 |
| 19 | 0 | 9.6947E-06 | -1.98038E-07 | 0 | 0 |
| 24 | 0 | -1.08769E-04 | 4.01759E-07 | -2.93577E-08 | 6.4799E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.05 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 63.65 | mm | 0.255 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0318 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.7 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 168.87 | mm | 0.675 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.0844 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.02 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.79769), `ih_3` (calculated 3.10155): the printed height
  is that without distortion.
