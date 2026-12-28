# Camera lens, 9 elements, 12.32 mm, f/1.85

- lens: US10816759B2/example-5
- source: US10816759B2
- example: Example 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.32
- f_number: 1.85
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
optical apparatus". It has 9 elements and 2 aspheric surfaces. The focal length is 12.32 mm at
f/1.85, with a half field of 24.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9916 | 0.9998 | 1.59551 / 39.24 | element 1 |
| 2 | 9.1462 | 2.186 | air |  |
| 3 | 19.1908 | 2.5 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 8.2492 | 8.3919 | air | asphere |
| 5 | 31.3899 | 5.1204 | 1.8515 / 40.78 | element 3 |
| 6 | -15.8833 | 1.0098 | 1.51742 / 52.43 | element 4 |
| 7 | 80.9349 | 10.0685 | air |  |
| 8 | infinity | 1.0843 | air | stop |
| 9 | 19.135 | 3.9659 | 1.6993 / 51.11 | element 5 |
| 10 | -47.6524 | 0.6445 | air |  |
| 11 | -58.856 | 0.9998 | 1.84666 / 23.78 | element 6 |
| 12 | 15.6119 | 1.0008 | air |  |
| 13 | infinity | 3.9399 | 1.6516 / 58.55 | element 7 |
| 14 | -8.985 | 0.9998 | 1.79952 / 42.24 | element 8 |
| 15 | -18.4669 | 0.1 | air |  |
| 16 | 27.5306 | 2.9227 | 1.7725 / 49.6 | element 9 |
| 17 | -73.4995 | 13 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.1789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.2299598E-05 | 2.3642596E-05 | -4.8252301E-06 | -5.7184196E-07 | 2.4702077E-07 | -8.2909959E-09 | -6.591231E-09 |
| 4 | 0 | -4.4954565E-04 | 6.0305732E-04 | -2.9397739E-04 | 3.5858875E-05 | 1.7194254E-05 | -5.7082924E-06 | -8.7689308E-08 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 3 | 7.3598348E-10 | 8.6480882E-11 | -1.6826637E-11 | -3.3615211E-13 | 1.9044946E-13 | -4.2971275E-15 | -1.092642E-15 |
| 4 | 2.3300229E-07 | -1.5300831E-08 | -4.6812644E-09 | 4.9593338E-10 | 5.0898146E-11 | -6.8219051E-12 | -2.8762632E-13 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 3 | 5.1962793E-17 | 2.5384292E-18 | -1.6357577E-19 |
| 4 | 4.504817E-14 | 6.6354316E-16 | -1.1683294E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.32 | mm | 0.0493 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.84 | mm | 0.0674 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
