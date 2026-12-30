# Camera lens, 8 elements, 30.15 to 23.19 mm, f/2.88 to 4.06

- lens: US9791677B2/table-3
- source: US9791677B2
- example: TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.15 to 23.19
- f_number: 2.88 to 4.06
- half_field_deg: 20.18 to 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 30.15 to 23.19 mm at
f/2.88 to 4.06, with a half field of 20.18 to 19.8 degrees. The table gives 3 positions.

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
| 1 | 30.15 | 2.88 | 20.18 | infinity | 0 | 2.05 | 22.65 |
| 2 | 28 | 3.33 | 19.84 | 50.583 | -0.501 | 8.51 | 16.19 |
| 3 | 23.19 | 4.06 | 19.8 | 20.007 | -1.0011 | 16.53 | 8.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -173.886 | 1.2 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 12.854 | 3.74 | air | asphere |
| 3 | 23.400 | 4.01 | 1.80100 / 34.97 | element 2 |
| 4 | -32.207 | 0.1 | air |  |
| 5 | -132.018 | 1.2 | 1.83481 / 42.73 | element 3 |
| 6 | 99.253 | 5.71 | air |  |
| 7 | infinity | 6.59 | air | stop |
| 8 | -10.677 | 1 | 1.75520 / 27.51 | element 4 |
| 9 | -5097.480 | 3.84 | 1.71700 / 47.92 | element 5 |
| 10 | -14.881 | 0.1 | air |  |
| 11 | 27.044 | 5.44 | 1.49700 / 81.61 | element 6, asphere |
| 12 | -15.287 | d12 | air | asphere |
| 13 | 63760.671 | 1 | 1.51633 / 64.06 | element 7, asphere |
| 14 | 16.139 | d14 | air | asphere |
| 15 | -1085.584 | 3.12 | 1.88100 / 40.14 | element 8 |
| 16 | -41.841 | 16.1 | air |  |
| 17 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.09049E-05 | -1.12291E-06 | 1.26085E-08 | -5.71221E-11 |
| 2 | -5.848 | 3.46807E-04 | -4.72057E-06 | 4.81395E-08 | -2.27218E-10 |
| 11 | 0 | -3.11921E-05 | -1.51884E-07 | 4.65354E-09 | -8.02115E-11 |
| 12 | 0 | 4.76339E-05 | 2.40882E-08 | 1.98303E-09 | -5.66114E-11 |
| 13 | 0 | -5.31299E-05 | 1.80243E-06 | -3.24793E-08 | 2.0988E-10 |
| 14 | 0 | -5.57847E-05 | 1.53899E-06 | -2.97334E-08 | 1.99682E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.15 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.501 |  | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00003 or the text next to it |
| m_3 | magnification | position 3 | -1.0011 |  | 0.012 | printed | TABLE-US-00003 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 50.583 mm | 0.75 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 20.007 mm | 0.75 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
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
