# Camera lens, 7 elements, 30.43 to 22.49 mm, f/3.56 to 5.04

- lens: US9791677B2/table-6
- source: US9791677B2
- example: TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.43 to 22.49
- f_number: 3.56 to 5.04
- half_field_deg: 19.945 to 19.575
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 30.43 to 22.49 mm at
f/3.56 to 5.04, with a half field of 19.945 to 19.575 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 30.43 | 3.56 | 19.945 | infinity | 0 | 1.8 | 19.92 |
| 2 | 27.8 | 4.07 | 19.615 | 54.799 | -0.5005 | 7.96 | 13.76 |
| 3 | 22.49 | 5.04 | 19.575 | 23.92 | -1.0007 | 15.56 | 6.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.619 | 1.2 | 1.58913 / 61.15 | element 1, asphere |
| 2 | 9.864 | 1.57 | air | asphere |
| 3 | 14.784 | 2.81 | 1.72342 / 37.95 | element 2 |
| 4 | -43.126 | 3.61 | air |  |
| 5 | infinity | 7 | air | stop |
| 6 | -8.479 | 0.8 | 1.76182 / 26.52 | element 3 |
| 7 | -211.110 | 3.32 | 1.79952 / 42.22 | element 4 |
| 8 | -12.930 | 0.1 | air |  |
| 9 | 30.372 | 4.35 | 1.49700 / 81.61 | element 5, asphere |
| 10 | -13.132 | d10 | air | asphere |
| 11 | -115.656 | 1 | 1.51633 / 64.06 | element 6, asphere |
| 12 | 16.396 | d12 | air | asphere |
| 13 | 634.004 | 3.34 | 1.83481 / 42.73 | element 7 |
| 14 | -40.668 | 16.04 | air |  |
| 15 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 16 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.32176E-05 | 5.4867E-07 | -1.4485E-08 | 1.39256E-10 |
| 2 | -1.967 | 1.28821E-04 | -6.24774E-08 | -1.87604E-08 | 2.57096E-10 |
| 9 | 0 | -2.85655E-05 | -1.62203E-07 | 3.86801E-09 | -7.91556E-11 |
| 10 | 0 | 7.16927E-05 | 1.84655E-07 | -1.83473E-09 | -2.03651E-11 |
| 11 | 0 | -9.84785E-06 | 1.29117E-06 | -3.74635E-08 | 3.33054E-10 |
| 12 | 0 | -1.28247E-05 | 1.02065E-06 | -3.21827E-08 | 2.85706E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.43 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0272 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 27.8 | mm | 0.111 | printed | TABLE-US-00006 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.5005 |  | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 22.49 | mm | 0.09 | printed | TABLE-US-00006 or the text next to it |
| m_3 | magnification | position 3 | -1.0007 |  | 0.012 | printed | TABLE-US-00006 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 54.799 mm | 0.75 | mm | 0.0139 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 22.49 | mm | 0.09 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 23.92 mm | 0.75 | mm | 0.0112 | printed | TABLE-US-00006 or the text next to it |
>>>>>>> origin/check-part-169

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Near positions: the object distance follows from the printed image distance. The magnification
  that belongs to it is printed in the patent.
- The printed angle is the full field; half of it is given here.
