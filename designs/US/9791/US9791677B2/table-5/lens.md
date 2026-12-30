# Camera lens, 7 elements, 30.58 to 22.78 mm, f/3.56 to 5.05

- lens: US9791677B2/table-5
- source: US9791677B2
- example: TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.58 to 22.78
- f_number: 3.56 to 5.05
- half_field_deg: 19.825 to 19.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 30.58 to 22.78 mm at
f/3.56 to 5.05, with a half field of 19.825 to 19.56 degrees. The table gives 3 positions.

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
| 1 | 30.58 | 3.56 | 19.825 | infinity | 0 | 1.8 | 20.76 |
| 2 | 28.12 | 4.09 | 19.54 | 54.957 | -0.5007 | 8.03 | 14.53 |
| 3 | 22.78 | 5.05 | 19.56 | 23.921 | -1.0002 | 15.76 | 6.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.408 | 1.2 | 1.58913 / 61.15 | element 1, asphere |
| 2 | 9.578 | 1.31 | air | asphere |
| 3 | 14.081 | 2.89 | 1.72342 / 37.95 | element 2 |
| 4 | -41.422 | 3.77 | air |  |
| 5 | infinity | 7 | air | stop |
| 6 | -8.131 | 0.8 | 1.76182 / 26.52 | element 3 |
| 7 | -58.304 | 3.21 | 1.78590 / 44.20 | element 4 |
| 8 | -12.090 | 0.1 | air |  |
| 9 | 30.612 | 4.36 | 1.49700 / 81.61 | element 5, asphere |
| 10 | -13.083 | d10 | air | asphere |
| 11 | -151.046 | 1 | 1.53071 / 55.69 | element 6, asphere |
| 12 | 16.484 | d12 | air | asphere |
| 13 | 588.028 | 3.22 | 1.90043 / 37.37 | element 7 |
| 14 | -43.923 | 15.44 | air |  |
| 15 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 16 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.76681E-05 | 5.98E-07 | -1.5278E-08 | 1.43938E-10 |
| 2 | -1.928 | 1.34322E-04 | -4.22036E-08 | -1.92115E-08 | 2.61862E-10 |
| 9 | 0 | -2.91531E-05 | -1.57669E-07 | 4.01153E-09 | -6.93487E-11 |
| 10 | 0 | 6.90386E-05 | 1.92499E-07 | -2.21848E-09 | -4.27557E-12 |
| 11 | 0 | -1.30994E-05 | 1.29625E-06 | -3.73529E-08 | 3.33059E-10 |
| 12 | 0 | -1.62184E-05 | 1.04955E-06 | -3.25661E-08 | 2.89548E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.58 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0257 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.12 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.5007 |  | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 22.78 | mm | 0.0911 | printed | TABLE-US-00005 or the text next to it |
| m_3 | magnification | position 3 | -1.0002 |  | 0.012 | printed | TABLE-US-00005 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 54.957 mm | 0.75 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 22.78 | mm | 0.0911 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 23.921 mm | 0.75 | mm | 0.0114 | printed | TABLE-US-00005 or the text next to it |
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
