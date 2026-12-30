# Camera lens, 7 elements, 29.4 to 20.39 mm, f/3.56 to 5.05

- lens: US9791677B2/table-1
- source: US9791677B2
- example: TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 29.4 to 20.39
- f_number: 3.56 to 5.05
- half_field_deg: 20.78 to 22.295
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 29.4 to 20.39 mm at
f/3.56 to 5.05, with a half field of 20.78 to 22.295 degrees. The table gives 3 positions.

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
| 1 | 29.4 | 3.56 | 20.78 | infinity | 0 | 1.81 | 16.41 |
| 2 | 25.5 | 4.17 | 21.425 | 49.748 | -0.5 | 6.87 | 11.35 |
| 3 | 20.39 | 5.05 | 22.295 | 20.073 | -0.999 | 12.79 | 5.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.643 | 1.2 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 13.015 | 4.03 | air | asphere |
| 3 | 20.388 | 2.23 | 1.68893 / 31.07 | element 2 |
| 4 | -82.712 | 2.45 | air |  |
| 5 | infinity | 9 | air | stop |
| 6 | -8.842 | 0.8 | 1.76182 / 26.52 | element 3 |
| 7 | -64.178 | 3.77 | 1.71700 / 47.92 | element 4 |
| 8 | -12.546 | 0.24 | air |  |
| 9 | 23.315 | 4.96 | 1.49700 / 81.61 | element 5, asphere |
| 10 | -13.786 | d10 | air | asphere |
| 11 | -89.300 | 1 | 1.53071 / 55.69 | element 6, asphere |
| 12 | 14.544 | d12 | air | asphere |
| 13 | 36.796 | 3.6 | 1.90043 / 37.37 | element 7 |
| 14 | 304.583 | 16.33 | air |  |
| 15 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 16 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.01018E-05 | -1.96853E-06 | 2.65259E-08 | -1.538E-10 |
| 2 | -1.512 | 1.11183E-04 | -2.30063E-06 | 2.43499E-08 | -9.7211E-11 |
| 9 | 0 | -4.27673E-05 | -1.38786E-07 | 3.67187E-09 | -1.97732E-11 |
| 10 | 0 | 7.10611E-05 | 7.09134E-08 | -1.19545E-10 | 1.25924E-11 |
| 11 | 0 | -3.8933E-05 | 1.59672E-06 | -2.82232E-08 | 1.74647E-10 |
| 12 | 0 | -6.45827E-05 | 1.3931E-06 | -2.72708E-08 | 1.69554E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.4 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 20.78 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25.5 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.5 |  | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.39 | mm | 0.0816 | printed | TABLE-US-00001 or the text next to it |
| m_3 | magnification | position 3 | -0.999 |  | 0.012 | printed | TABLE-US-00001 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 49.748 mm | 0.75 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.39 | mm | 0.0816 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 20.073 mm | 0.75 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
>>>>>>> origin/check-part-169

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
- Near positions: the object distance follows from the printed image distance. The magnification
  that belongs to it is printed in the patent.
