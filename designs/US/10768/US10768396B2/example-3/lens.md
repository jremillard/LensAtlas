# Wide-angle lens, 14 elements, 7.14 mm, f/2.88

- lens: US10768396B2/example-3
- source: US10768396B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.88
- half_field_deg: 57.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 8 aspheric surfaces. The focal length is 7.14 mm at f/2.88, with a
half field of 57.35 degrees.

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
- Half field: 57.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.534 | 2.7 | 1.883 / 40.8 | element 1 |
| 2 | 22.807 | 4.64 | air |  |
| 3 | 27.509 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | 18.423 | 3.24 | air |  |
| 5 | 22.194 | 2.5 | 1.8061 / 40.88 | element 3, asphere |
| 6 | 12.308 | 11.39 | air | asphere |
| 7 | -52.674 | 1.7 | 1.437 / 95.1 | element 4 |
| 8 | 28.15 | 4.17 | 1.8061 / 33.27 | element 5 |
| 9 | 176.442 | 28.14 | air |  |
| 10 | 15.571 | 4 | 1.8061 / 40.88 | element 6, asphere |
| 11 | 20.314 | 6.89 | air | asphere |
| 12 | infinity | 1.25 | air | stop |
| 13 | 37.996 | 0.75 | 1.673 / 38.15 | element 7 |
| 14 | 25.377 | 2.82 | 1.497 / 81.54 | element 8 |
| 15 | -21.144 | 2.93 | air |  |
| 16 | -12.171 | 0.8 | 1.51633 / 64.14 | element 9 |
| 17 | 12.171 | 3.09 | 1.497 / 81.54 | element 10 |
| 18 | -2449.791 | 0.15 | air |  |
| 19 | 22.985 | 4.06 | 1.437 / 95.1 | element 11 |
| 20 | -17.837 | 0.15 | air |  |
| 21 | 42.216 | 3 | 1.497 / 81.61 | element 12, asphere |
| 22 | -22.203 | 1 | air | asphere |
| 23 | -222.327 | 0.8 | 1.90366 / 31.32 | element 13 |
| 24 | 17.758 | 1.66 | air |  |
| 25 | 33.753 | 3.81 | 1.51633 / 64.06 | element 14, asphere |
| 26 | -38.501 | 14.74 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 5.37803E-05 | -3.98313E-07 | 1.09495E-09 | -1.05283E-12 | 0 |
| 6 | -0.478 | 4.93152E-05 | -5.07624E-07 | -1.02107E-09 | 1.42456E-11 | -3.67902E-14 |
| 10 | 0 | 4.49075E-05 | 3.50017E-07 | -1.81083E-10 | 3.28059E-11 | 0 |
| 11 | 2.202 | 6.05422E-05 | 8.77251E-07 | -9.79817E-09 | 1.99367E-10 | 0 |
| 21 | 0 | -5.69423E-05 | 7.115E-08 | -6.67964E-09 | 1.999E-11 | 0 |
| 22 | 0 | 2.96556E-05 | 1.3588E-07 | -6.35669E-09 | 3.90872E-11 | 0 |
| 25 | 0 | 1.36963E-05 | -1.93487E-07 | 3.03819E-10 | 0 | 0 |
| 26 | 0 | 4.17364E-05 | -3.01793E-07 | 1.61491E-09 | -1.53276E-11 | 5.82244E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.355 deg | 10.16 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
