# Camera lens, 14 elements, 22.66 mm, f/1.58

- lens: US9739985B2/example-2
- source: US9739985B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.66
- f_number: 1.58
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 14 elements and 3 aspheric surfaces. The focal length is 22.66 mm at f/1.58, with
a half field of 29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.01 | 4.8 | 1.491 / 57.58 | element 1, asphere |
| 2 | -82.51 | 1.86 | air | asphere |
| 3 | 119.148 | 2 | 1.48749 / 70.23 | element 2 |
| 4 | 27.331 | 7 | air |  |
| 5 | 132.92 | 3.5 | 1.80518 / 25.42 | element 3 |
| 6 | infinity | 6.16 | air |  |
| 7 | -33.923 | 1.6 | 1.497 / 81.54 | element 4 |
| 8 | 154.987 | 18.45 | air |  |
| 9 | 95.485 | 6.71 | 1.7859 / 44.2 | element 5 |
| 10 | -93.954 | 0.83 | air |  |
| 11 | 53.98 | 8.19 | 1.834 / 37.16 | element 6 |
| 12 | -78.372 | 1.6 | 1.84666 / 23.78 | element 7 |
| 13 | 106.528 | 24.96 | air |  |
| 14 | 54.212 | 4.19 | 1.51633 / 64.14 | element 8 |
| 15 | -267.008 | 2.55 | air |  |
| 16 | -73.156 | 0.2 | 1.52516 / 53.74 | element 9, asphere |
| 17 | -93.736 | 1.2 | 1.64769 / 33.79 | element 10 |
| 18 | 50.386 | 6.06 | air |  |
| 19 | -31.067 | 1.26 | 1.76182 / 26.52 | element 11 |
| 20 | 44.831 | 7.23 | 1.618 / 63.33 | element 12 |
| 21 | -34.856 | 3.41 | air |  |
| 22 | 220.805 | 6.35 | 1.801 / 34.97 | element 13 |
| 23 | -44.758 | 0.5 | air |  |
| 24 | 82.809 | 5.45 | 1.618 / 63.33 | element 14 |
| 25 | -113.748 | 10.32 | air |  |
| 26 | infinity | 32 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.001517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7005374 | 1.4741017E-19 | 3.3430787E-05 | -3.4337147E-07 | -6.7188109E-08 | 1.2376254E-09 | 7.957935E-11 | -4.5141233E-13 |
| 2 | -20.100779 | -6.1281958E-19 | 2.8512713E-05 | -1.0495234E-06 | 4.0002032E-08 | -4.4932294E-09 | 1.2089807E-10 | 7.4038285E-12 |
| 16 | 0 | -2.0731513E-18 | 7.7053899E-05 | -1.0684122E-04 | 5.5079146E-05 | -1.4554614E-05 | 1.5630904E-06 | 1.315819E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.2115281E-13 | 2.7797258E-16 | 1.0756097E-16 | -1.8774987E-19 | -4.802893E-20 | 5.5282812E-23 | 8.4608621E-24 |
| 2 | -2.8146742E-13 | -6.4886087E-15 | 1.9455449E-16 | 6.164755E-18 | -1.7241914E-20 | -4.9135158E-21 | -1.392927E-23 |
| 16 | -5.3781743E-08 | 4.0392333E-09 | 2.9972842E-10 | -6.2537111E-11 | 2.1387444E-12 | 1.902056E-13 | -1.7171442E-14 |

| surface | A17 |
|---|---|
| 1 | -5.6796018E-27 |
| 2 | 1.4686884E-24 |
| 16 | 3.9503356E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.66 | mm | 0.0906 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.42 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.2 deg | 12.455 | mm | 0.249 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
