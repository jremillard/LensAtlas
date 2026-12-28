# Zoom lens, 8 elements, 4.521 to 21.585 mm, f/2.22 to 5.85

- lens: US9182575B2/embodiment-7
- source: US9182575B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.521 to 21.585
- f_number: 2.22 to 5.85
- half_field_deg: 42.02 to 10.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 5 aspheric surfaces. The focal length is
4.521 to 21.585 mm at f/2.22 to 5.85, with a half field of 42.02 to 10.06 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5209 | 2.21864 | 42.0205 | 13.1497 | 3.3156 | 3.4993 | 0.822968 |
| 2 | 10.2608 | 3.44045 | 20.9626 | 4.0849 | 10.566 | 3.1773 | 0.801565 |
| 3 | 21.585 | 5.85342 | 10.0596 | 0.3 | 23.8497 | 2.6559 | 0.794525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 577.057 | 0.1 | 1.772 / 50 | element 1, asphere |
| 2 | 5.175 | 2.02 | air | asphere |
| 3 | 8.864 | 0.787 | 1.99537 / 20.7 | element 2 |
| 4 | 14.431 | d4 | air |  |
| 5 | 4.718 | 1.223 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 21.378 | 0.15 | air |  |
| 7 | 6.211 | 0.976 | 1.72 / 50.3 | element 4 |
| 8 | 48.767 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 48.767 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.375 | 0.798 | air |  |
| 11 | 24.643 | 0.558 | 1.834 / 37.3 | element 7 |
| 12 | -29.286 | 0.448 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 25.291 | 1.014 | 1.51835 / 70.3 | element 8, asphere |
| 15 | -14.937 | d15 | air | asphere |
| 16 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.41328E-04 | 1.77078E-05 | -3.80834E-07 | -1.9626E-09 | 1.69558E-10 | -1.70289E-12 | 0 |
| 2 | -4.07113 | 3.01642E-03 | -1.53223E-04 | 1.09812E-05 | -4.52714E-07 | 8.75368E-09 | -1.94024E-11 | -1.24676E-12 |
| 5 | 0 | -5.25358E-04 | -2.4142E-05 | -1.41858E-06 | 2.33286E-07 | -2.78033E-09 | -1.46078E-09 | 0 |
| 14 | 0 | 6.43797E-04 | -1.59684E-04 | 1.78702E-05 | -1.01388E-06 | 2.02058E-08 | 0 | 0 |
| 15 | 0 | 1.00911E-03 | -1.8149E-04 | 1.93687E-05 | -1.05735E-06 | 2.05281E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5209 | mm | 0.0181 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.82306 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0205 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 10.2608 | mm | 0.041 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.80178 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9626 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 21.585 | mm | 0.0863 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79515 | mm | 0.0108 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0596 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
