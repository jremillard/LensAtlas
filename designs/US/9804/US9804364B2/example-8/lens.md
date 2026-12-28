# Miniature camera lens, 6 elements, 6.492 mm, f/2.3

- lens: US9804364B2/example-8
- source: US9804364B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.492
- f_number: 2.3
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.492 mm at f/2.3, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -121.481 | 1.498 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -10.738 | 0.05 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 5.787 | 1.069 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.075 | 0.071 | air | asphere |
| 6 | 7.376 | 0.5 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.795 | 0.822 | air | asphere |
| 8 | 23.065 | 0.624 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 12.062 | 0.457 | air | asphere |
| 10 | -9.734 | 1.374 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.915 | 0.614 | air | asphere |
| 12 | 656.055 | 0.98 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.145 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.512E-03 | 4.993E-04 | -1.992E-05 | 0 | 0 | 0 | 0 |
| 2 | 0 | 3.944E-03 | -1.77E-04 | 1.572E-04 | 0 | 0 | 0 | 0 |
| 4 | -0.4119 | 6.709E-03 | -1.463E-03 | 2.364E-04 | -8.65E-05 | 0 | 0 | 0 |
| 5 | 7.182 | 1.294E-02 | -7.818E-03 | 2.106E-03 | -2.137E-04 | 0 | 0 | 0 |
| 6 | 0 | -9.917E-03 | -3.025E-04 | -1.057E-03 | 5.066E-04 | -5.669E-05 | 0 | 0 |
| 7 | -3.898 | -3.701E-03 | 5.578E-03 | -2.371E-03 | 5.268E-04 | -4.496E-05 | 0 | 0 |
| 8 | 0 | -1.94E-02 | 8.988E-04 | 8.515E-04 | -1.447E-04 | 4.245E-06 | 0 | 0 |
| 9 | 0 | -1.611E-02 | 1.714E-04 | 2.262E-04 | -9.236E-06 | -1.041E-06 | 0 | 0 |
| 10 | 0 | 1.342E-03 | -1.961E-04 | -2.509E-04 | 6.816E-05 | -5.172E-06 | 0 | 0 |
| 11 | -3.306 | -1.329E-02 | 3.189E-03 | -5.55E-04 | 8.673E-05 | -5.194E-06 | -1.005E-07 | 1.288E-08 |
| 12 | 0 | -1.186E-02 | 8.617E-04 | -1.559E-05 | 6.579E-08 | -3.94E-08 | 2.195E-09 | -3.268E-11 |
| 13 | -5.672 | -9.221E-03 | 9.387E-04 | -7.46E-05 | 3.53E-06 | -9.134E-08 | 9.866E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.492 | mm | 0.026 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
