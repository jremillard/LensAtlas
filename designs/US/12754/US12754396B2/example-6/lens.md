# Wide-angle lens, 17 elements, 24.254 mm, f/2.57

- lens: US12754396B2/example-6
- source: US12754396B2
- example: Example 6, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.254
- f_number: 2.57
- half_field_deg: 49.16
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 17 elements and 7 aspheric
surfaces. The focal length is 24.254 mm at f/2.57, with a half field of 49.16 degrees.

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
- Half field: 49.1591 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.7288 | 1.9994 | 1.717 / 47.9 | element 1 |
| 2 | 17.9975 | 5.0223 | air |  |
| 3 | 27.5285 | 1.5251 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 17.2868 | 8.9464 | air | asphere |
| 5 | -207.5166 | 2.3318 | 1.497 / 81.6 | element 3 |
| 6 | 24.0131 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 24.0131 | 7.6895 | 1.834 / 37.3 | element 5 |
| 8 | -370.137 | 7.7419 | air |  |
| 9 | -35.5096 | 2.747 | 1.92119 / 24 | element 6 |
| 10 | 79.6626 | 0.3146 | air |  |
| 11 | 32.8168 | 8.4621 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -98.4336 | 1.5566 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 45.3073 | 1.5 | 1.8061 / 40.7 | element 8 |
| 15 | 25.6459 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 25.6459 | 6.9478 | 1.55032 / 75.5 | element 10 |
| 17 | -21.7239 | 0.6247 | air |  |
| 18 | 57.5634 | 3.0174 | 1.98612 / 16.5 | element 11 |
| 19 | 720.4919 | 0.6405 | air |  |
| 20 | -1012.6856 | 1.5664 | 1.68948 / 31 | element 12, asphere |
| 21 | 24.3856 | 8.7034 | air | asphere |
| 22 | 95.2172 | 7.0487 | 1.497 / 81.6 | element 13 |
| 23 | -28.9091 | 2.9657 | air |  |
| 24 | -83.3333 | 2.5773 | 1.6727 / 32.2 | element 14 |
| 25 | 435.6451 | 3.1778 | air |  |
| 26 | -57.4624 | 1.5338 | 1.77047 / 29.7 | element 15 |
| 27 | 49.7518 | 0.01 | 1.56732 / 42.8 | element 16 |
| 28 | 49.7518 | 6.6542 | 1.55332 / 71.7 | element 17 |
| 29 | -47.3146 | 15.8 | air | asphere |
| 30 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 31 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.61133E-05 | -2.78762E-07 | 8.84106E-10 | -1.32897E-12 | 0 |
| 4 | 0 | 3.61281E-05 | -3.30742E-07 | 3.68318E-10 | 1.29978E-12 | -9.28779E-15 |
| 11 | 0 | 1.0521E-05 | 4.74583E-08 | -2.1298E-11 | -2.41604E-12 | 7.15596E-15 |
| 12 | 0 | 4.05048E-05 | 7.537E-08 | 6.86741E-10 | -5.86445E-12 | 1.08705E-14 |
| 20 | 0 | -2.22411E-05 | 2.20881E-07 | -1.24239E-09 | 2.8371E-12 | 0 |
| 21 | 0 | -2.28049E-05 | 2.11857E-07 | -1.20427E-09 | 2.64812E-12 | 0 |
| 29 | 0 | 1.69445E-05 | 3.03606E-09 | -1.54491E-13 | -1.87715E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2537 | mm | 0.097 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.1591 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
