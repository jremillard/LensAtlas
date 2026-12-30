# Camera lens, 7 elements, 30.6 to 22.67 mm, f/2.88 to 4.05

- lens: US9791677B2/table-4
- source: US9791677B2
- example: TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.6 to 22.67
- f_number: 2.88 to 4.05
- half_field_deg: 19.905 to 19.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Inner focus macrolens and image pickup device
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 30.6 to 22.67 mm at
f/2.88 to 4.05, with a half field of 19.905 to 19.38 degrees. The table gives 3 positions.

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
| 1 | 30.6 | 2.88 | 19.905 | infinity | 0 | 1.78 | 20.65 |
| 2 | 27.87 | 3.27 | 19.495 | 51.51 | -0.5 | 8.16 | 14.27 |
| 3 | 22.67 | 4.05 | 19.38 | 20.396 | -1 | 16.05 | 6.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.446 | 1.2 | 1.58913 / 61.15 | element 1, asphere |
| 2 | 14.422 | 4.19 | air | asphere |
| 3 | 29.896 | 4 | 1.76200 / 40.10 | element 2 |
| 4 | -29.896 | 7.73 | air |  |
| 5 | infinity | 7.5 | air | stop |
| 6 | -11.586 | 1 | 1.78472 / 25.68 | element 3 |
| 7 | -136.109 | 3.5 | 1.79952 / 42.22 | element 4 |
| 8 | -16.571 | 0.1 | air |  |
| 9 | 31.265 | 5.17 | 1.49700 / 81.61 | element 5, asphere |
| 10 | -15.837 | d10 | air | asphere |
| 11 | -116.043 | 1 | 1.53071 / 55.69 | element 6, asphere |
| 12 | 18.443 | d12 | air | asphere |
| 13 | -672.762 | 3.05 | 1.91082 / 35.25 | element 7 |
| 14 | -42.321 | 17.03 | air |  |
| 15 | infinity | 6.08 | 1.51633 / 64.14 | prism, filter or cover glass |
| 16 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.46808E-06 | -3.8984E-07 | 5.33152E-09 | -2.84776E-11 |
| 2 | -5.763 | 2.08526E-04 | -2.44925E-06 | 2.31805E-08 | -1.07958E-10 |
| 9 | 0 | -2.5104E-05 | -3.08365E-08 | 1.04837E-09 | -3.2445E-11 |
| 10 | 0 | 4.3524E-05 | 1.2655E-07 | -1.40153E-09 | -1.40823E-11 |
| 11 | 0 | 6.8882E-05 | -1.18294E-06 | 7.63911E-09 | -8.60382E-12 |
| 12 | 0 | 7.52909E-05 | -1.42844E-06 | 1.06381E-08 | -2.32046E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.6 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.75 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 27.87 | mm | 0.111 | printed | TABLE-US-00004 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.5 |  | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22.67 | mm | 0.0907 | printed | TABLE-US-00004 or the text next to it |
| m_3 | magnification | position 3 | -1 |  | 0.012 | printed | TABLE-US-00004 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 51.51 mm | 0.75 | mm | 0.0139 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22.67 | mm | 0.0907 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 20.396 mm | 0.75 | mm | 0.0113 | printed | TABLE-US-00004 or the text next to it |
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
