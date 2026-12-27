# Zoom lens, 17 elements, 4.28 to 168.87 mm, f/1.65 to 5.6

- lens: US9715090B2/embodiment-2
- source: US9715090B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 168.87
- f_number: 1.65 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 4.28 to 168.87
mm at f/1.65 to 5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 1.65 | not given | 0.69 | 30.05 | 8.06 | 3.78 |
| 2 | 63.65 | 5.13 | not given | 26.25 | 4.48 | 2.56 | 9.28 |
| 3 | 168.87 | 5.6 | not given | 29.74 | 1 | 11.23 | 0.61 |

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
| 16 | infinity | 1.5 | air | stop |
| 17 | 15.571 | 2.97 | 1.6935 / 53.2 | element 10, asphere |
| 18 | -1612.945 | 0.1 | air | asphere |
| 19 | 25.01 | 1.94 | 1.53826 / 75.9 | element 11 |
| 20 | 357.658 | 0.1 | air |  |
| 21 | 30.103 | 0.6 | 1.98074 / 21.8 | element 12 |
| 22 | 18.142 | d22 | air |  |
| 23 | 28.511 | 1.31 | 1.55332 / 71.7 | element 13, asphere |
| 24 | -105.864 | 0.1 | air |  |
| 25 | 17.838 | 0.5 | 1.95906 / 17.5 | element 14 |
| 26 | 12.863 | 2.69 | 1.497 / 81.5 | element 15 |
| 27 | -25.752 | d27 | air |  |
| 28 | -20.696 | 0.5 | 1.97085 / 33.1 | element 16 |
| 29 | 9.557 | 2.24 | air |  |
| 30 | 16.48 | 1.74 | 1.71139 / 29.5 | element 17 |
| 31 | -14.202 | 0.5 | air |  |
| 32 | infinity | 2.2 | 1.516 / 64.2 |  |
| 33 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -4.05207E-05 | -2.89504E-07 | 1.24205E-09 | -1.81816E-11 |
| 18 | 0 | 9.6947E-06 | -1.98038E-07 | 0 | 0 |
| 23 | 0 | -1.08769E-04 | 4.01759E-07 | -2.93577E-08 | 6.4799E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 63.65 | mm | 0.255 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0318 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 168.87 | mm | 0.675 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.0844 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
