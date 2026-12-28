# Zoom lens, 9 elements, 3.4 to 18.83 mm, f/2.57 to 7.23

- lens: US9274326B2/embodiment-10
- source: US9274326B2
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 18.83
- f_number: 2.57 to 7.23
- half_field_deg: 64.42 to 11.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 9 elements and 9 aspheric surfaces. The focal length is
3.4 to 18.83 mm at f/2.57 to 7.23, with a half field of 64.42 to 11.67 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.3998 | 2.57456 | 64.4222 | 11.9692 | 2.3 | 1.6 | 0.5 | 0.487836 |
| 2 | 7.9973 | 3.94536 | 26.9312 | 3.8733 | 3.7051 | 4.754 | 0.1208 | 0.518948 |
| 3 | 18.8304 | 7.22984 | 11.6654 | 0.5 | 4.5 | 13.7692 | 0.1 | 0.444945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0499 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 6.3471 | 3.5786 | air |  |
| 3 | 49.9866 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 7.4881 | 0.589 | air | asphere |
| 5 | 8.1339 | 1.3313 | 2.102 / 16.8 | element 3, asphere |
| 6 | 13.3848 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.5657 | 2.8203 | 1.5168 / 64.2 | element 4 |
| 9 | -5.9889 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | -11.5969 | 0.15 | air |  |
| 11 | 2.7564 | 0.6465 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 2.2877 | d12 | air | asphere |
| 13 | 7.6077 | 0.6 | 1.52996 / 55.8 | element 7, asphere |
| 14 | 5.0412 | d14 | air | asphere |
| 15 | 58.5891 | 1.209 | 1.8047 / 41 | element 8, asphere |
| 16 | -17.5875 | d16 | air |  |
| 17 | -24.0272 | 0.5 | 1.52996 / 55.8 | element 9 |
| 18 | -50 | 0.31 | air |  |
| 19 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.41446E-03 | 2.42374E-04 | -6.91185E-06 | 7.09336E-08 | 0 | 0 | 0 |
| 4 | 0 | -2.98265E-03 | 2.26192E-04 | -4.06884E-06 | -9.20861E-09 | 0 | 0 | 0 |
| 5 | 0 | -1.60318E-04 | 6.93122E-05 | -6.07853E-06 | 4.28211E-07 | -3.03173E-08 | 1.13058E-09 | -1.50921E-11 |
| 6 | 0 | -4.83725E-04 | 1.09967E-04 | -8.30018E-06 | 1.83569E-07 | -2.07628E-10 | 0 | 0 |
| 11 | 0 | -7.45206E-03 | -1.91587E-03 | -3.69489E-04 | 7.79199E-06 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | -4.50078E-03 | -2.4152E-03 | -7.75872E-04 | 5.69121E-05 | 0 | 0 | 0 |
| 13 | 0 | -1.26864E-02 | 1.58808E-03 | -1.50148E-04 | 9.54297E-06 | 0 | 0 | 0 |
| 14 | 0 | -1.43538E-02 | 1.7368E-03 | -1.70727E-04 | 9.50247E-06 | 0 | 0 | 0 |
| 15 | 0 | -5.69331E-04 | 2.82817E-05 | -3.67676E-07 | -8.31204E-09 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3998 | mm | 0.0136 | printed | TABLE-US-00028 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48792 | mm | 0.006 | printed | TABLE-US-00028 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.4222 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 7.9973 | mm | 0.032 | printed | TABLE-US-00028 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51915 | mm | 0.006 | printed | TABLE-US-00028 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.9312 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 18.8304 | mm | 0.0753 | printed | TABLE-US-00028 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.44564 | mm | 0.00942 | printed | TABLE-US-00028 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6654 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.6904): compared at half of the printed wide half angle;
  the printed 64.4222 deg is the half field.
- **Doubtful value** `ih_2` (calculated 3.90881): the printed height may be that of the image
  sensor, or a rounded field angle.
