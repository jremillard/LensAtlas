# Zoom lens, 9 elements, 4.55 to 21.507 mm, f/2.26 to 5.91

- lens: US9182575B2/embodiment-9
- source: US9182575B2
- example: Embodiment 9, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 21.507
- f_number: 2.26 to 5.91
- half_field_deg: 41.9 to 10.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 9 elements and 5 aspheric surfaces. The focal length is
4.55 to 21.507 mm at f/2.26 to 5.91, with a half field of 41.9 to 10.09 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5498 | 2.26419 | 41.9033 | 13.136 | 3.5311 | 3.555 | 0.384463 |
| 2 | 10.2364 | 3.48945 | 20.9704 | 4.1603 | 10.683 | 3.1597 | 0.364671 |
| 3 | 21.5074 | 5.90718 | 10.0886 | 0.3 | 23.7691 | 2.8168 | 0.321988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1695.369 | 0.1 | 1.772 / 50 | element 1, asphere |
| 2 | 5 | 2.02 | air | asphere |
| 3 | 8.67 | 0.787 | 1.99537 / 20.7 | element 2 |
| 4 | 14.488 | d4 | air |  |
| 5 | 4.692 | 1.223 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 19.359 | 0.15 | air |  |
| 7 | 6.133 | 0.976 | 1.72 / 50.3 | element 4 |
| 8 | 61.32 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 61.32 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.368 | 0.798 | air |  |
| 11 | 24.075 | 0.558 | 1.834 / 37.3 | element 7 |
| 12 | -26.221 | 0.488 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 42.121 | 1.014 | 1.51835 / 70.3 | element 8, asphere |
| 15 | -14.33 | d15 | air | asphere |
| 16 | 25.046 | 0.5 | 1.5168 / 64.2 | element 9 |
| 17 | 43.184 | 0.4 | air |  |
| 18 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.78655E-04 | 1.7885E-05 | -3.97728E-07 | -1.54273E-09 | 1.76094E-10 | -1.8717E-12 | 0 |
| 2 | -3.7973 | 3.0328E-03 | -1.51755E-04 | 1.07402E-05 | -4.5107E-07 | 8.93059E-09 | -1.72068E-11 | -1.39873E-12 |
| 5 | 0 | -5.25998E-04 | -2.96663E-05 | 4.2146E-07 | 1.28255E-07 | -2.65635E-08 | 8.48687E-10 | 0 |
| 14 | 0 | 6.43797E-04 | -1.59684E-04 | 1.78702E-05 | -1.01388E-06 | 2.02058E-08 | 0 | 0 |
| 15 | 0 | 1.00911E-03 | -1.8149E-04 | 1.93687E-05 | -1.05735E-06 | 2.05281E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5498 | mm | 0.0182 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40673 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.9033 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 10.2364 | mm | 0.0409 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38827 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9704 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 21.5074 | mm | 0.086 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.34716 | mm | 0.0108 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0886 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 0.384463), `bf_2` (calculated 0.364671), `bf_3` (calculated
  0.321988): printed BF 0.40673/0.38827/0.34716 disagrees with the table (paraxial
  0.384/0.365/0.322; spaces plus BF exceed the printed overall length 30.1928).
