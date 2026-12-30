# Camera lens, 8 elements, 30.6 to 23.12 mm, f/2.88 to 4.05

- lens: US9791677B2/table-2
- source: US9791677B2
- example: TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.6 to 23.12
- f_number: 2.88 to 4.05
- half_field_deg: 19.84 to 20.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 30.6 to 23.12 mm at
f/2.88 to 4.05, with a half field of 19.84 to 20.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 30.6 | 2.88 | 19.84 | infinity | 0 | 1.8 | 23.3 |
| 2 | 27.94 | 3.37 | 19.79 | 51.048 | -0.5008 | 7.86 | 17.24 |
| 3 | 23.12 | 4.05 | 20.05 | 20.032 | -1.0014 | 15.39 | 9.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -132.122 | 1.2 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 13.974 | 5.18 | air | asphere |
| 3 | 27.759 | 3.62 | 1.80100 / 34.97 | element 2 |
| 4 | -30.669 | 0.25 | air |  |
| 5 | -95.570 | 1.2 | 1.83481 / 42.73 | element 3 |
| 6 | 275.667 | 4.45 | air |  |
| 7 | infinity | 7.47 | air | stop |
| 8 | -10.861 | 1 | 1.78470 / 26.29 | element 4 |
| 9 | -71.887 | 3.59 | 1.71700 / 47.92 | element 5 |
| 10 | -14.552 | 0.43 | air |  |
| 11 | 27.788 | 5.38 | 1.49700 / 81.61 | element 6, asphere |
| 12 | -15.545 | d12 | air | asphere |
| 13 | 173.501 | 1 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 14.965 | d14 | air | asphere |
| 15 | -749.082 | 2.88 | 1.91082 / 35.25 | element 8 |
| 16 | -45.630 | 14.9 | air |  |
| 17 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.43298E-05 | -1.60043E-06 | 1.82193E-08 | -8.42615E-11 |
| 2 | -7.607 | 3.82673E-04 | -5.84659E-06 | 6.36029E-08 | -3.11239E-10 |
| 11 | 0 | -3.52687E-05 | -9.37214E-08 | 3.67259E-09 | -7.37681E-11 |
| 12 | 0 | 4.3442E-05 | 2.66574E-08 | 1.6438E-09 | -5.34814E-11 |
| 13 | 0 | -8.70244E-05 | 2.11602E-06 | -3.29988E-08 | 1.9976E-10 |
| 14 | 0 | -9.64721E-05 | 1.81187E-06 | -2.98767E-08 | 1.83932E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.6 | mm | 0.122 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 27.94 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.5008 |  | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.12 | mm | 0.0925 | printed | TABLE-US-00002 or the text next to it |
| m_3 | magnification | position 3 | -1.0014 |  | 0.012 | printed | TABLE-US-00002 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 51.048 mm | 0.75 | mm | 0.014 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.12 | mm | 0.0925 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 20.032 mm | 0.75 | mm | 0.0116 | printed | TABLE-US-00002 or the text next to it |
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
