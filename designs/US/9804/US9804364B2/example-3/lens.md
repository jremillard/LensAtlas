# Miniature camera lens, 6 elements, 6.805 mm, f/2.44

- lens: US9804364B2/example-3
- source: US9804364B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.805
- f_number: 2.44
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.805 mm at f/2.44, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -300 | 1.5 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -4.578 | 0.1 | air | asphere |
| 3 | infinity | 0.106 | air | stop |
| 4 | 66.236 | 0.866 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.072 | 0.04 | air | asphere |
| 6 | 9.53 | 0.6 | 1.6142 / 25.58 | element 3, asphere |
| 7 | 3.046 | 0.874 | air | asphere |
| 8 | 8.116 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 6.3 | 0.509 | air | asphere |
| 10 | -14.45 | 1.624 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.955 | 0.518 | air | asphere |
| 12 | -30.32 | 1.12 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.3 | 1.3 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.71E-03 | 3.122E-04 | 3.423E-05 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1.722E-02 | -3.538E-03 | 6.446E-04 | 0 | 0 | 0 | 0 |
| 4 | 99 | 1.307E-02 | -5.675E-03 | 8.075E-04 | -9.706E-05 | 0 | 0 | 0 |
| 5 | 8.917 | 5.277E-03 | -6.442E-03 | 1.844E-03 | -1.06E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.627E-03 | -1.321E-03 | -8.583E-04 | 6.041E-04 | -8.317E-05 | 0 | 0 |
| 7 | -2.635 | -4.199E-03 | 5.108E-03 | -2.301E-03 | 5.242E-04 | -4.585E-05 | 0 | 0 |
| 8 | 0 | -1.962E-02 | 7.366E-05 | 7.34E-04 | -1.023E-04 | 3.112E-06 | 0 | 0 |
| 9 | 0 | -1.477E-02 | -1.939E-04 | 2.086E-04 | -1.163E-05 | -1.405E-07 | 0 | 0 |
| 10 | 0 | 1.872E-03 | 2.391E-04 | -2.796E-04 | 5.937E-05 | -3.91E-06 | 0 | 0 |
| 11 | -3.259 | -1.35E-02 | 2.921E-03 | -5.382E-04 | 8.817E-05 | -5.129E-06 | -1.003E-07 | 1.194E-08 |
| 12 | 0 | -1.114E-02 | 8.816E-04 | -1.528E-05 | 4.032E-08 | -4.031E-08 | 2.154E-09 | -3.03E-11 |
| 13 | -6.036 | -8.849E-03 | 9.264E-04 | -7.625E-05 | 3.597E-06 | -8.904E-08 | 9.13E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.805 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
