# Camera lens, 13 elements, 6.29 mm, f/2.06

- lens: US9575295B2/example-1
- source: US9575295B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.06
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 10 aspheric surfaces. The focal length is 6.29 mm at f/2.06, with a half field of 42.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.2192 | 1.11 | 1.91082 / 35.25 | element 1 |
| 2 | 35.7119 | 7.0608 | 1.59282 / 68.63 | element 2 |
| 3 | -165.426 | 0.1 | air |  |
| 4 | 33.482 | 4.6925 | 1.72916 / 54.68 | element 3 |
| 5 | 141.4516 | 0.9202 | air |  |
| 6 | 47.0526 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 7.0608 | 5.0157 | air | asphere |
| 8 | -19.4913 | 0.7 | 1.881 / 40.14 | element 5 |
| 9 | 102.1156 | 0.1 | air |  |
| 10 | 25.4647 | 2.1998 | 1.95906 / 17.47 | element 6 |
| 11 | -93.3475 | 19.3091 | air |  |
| 12 | infinity | 2.3 | air | stop |
| 13 | 13.373 | 3.5002 | 1.68893 / 31.08 | element 7, asphere |
| 14 | 80.5753 | 0.1 | air | asphere |
| 15 | 15.5791 | 3.3877 | 1.497 / 81.54 | element 8 |
| 16 | -47.9471 | 0.5 | 1.7552 / 27.51 | element 9 |
| 17 | 10.3264 | 2.4631 | air |  |
| 18 | 11.9036 | 3.794 | 1.4971 / 81.56 | element 10, asphere |
| 19 | -10.0297 | 2.2364 | air | asphere |
| 20 | 12.6049 | 2.0524 | 1.59282 / 68.63 | element 11 |
| 21 | infinity | 0.603 | air |  |
| 22 | -17.0873 | 0.7 | 1.8208 / 42.71 | element 12, asphere |
| 23 | 9.8542 | 3.6868 | air | asphere |
| 24 | 21.0362 | 3.083 | 1.80139 / 45.45 | element 13, asphere |
| 25 | -32.9609 | 2 | air | asphere |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 3.0593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.1536679E-05 | 3.2057065E-06 | -1.5915324E-06 | 3.0418662E-07 | -1.3103328E-08 | -7.251979E-10 | -3.7200289E-11 |
| 7 | -2.5612011 | 6.5636953E-04 | 7.8733704E-05 | -4.1131982E-05 | 5.6926986E-06 | 5.6881422E-08 | -7.2373507E-08 | -2.1833682E-09 |
| 13 | 0 | -7.0470241E-05 | 1.1113949E-05 | -1.7265597E-06 | -1.0021079E-07 | 8.1562915E-08 | -2.7109847E-09 | -2.8577722E-09 |
| 14 | 0 | -1.2992795E-05 | 9.1086179E-06 | -3.1065189E-07 | -1.3680178E-07 | 1.8228321E-08 | 1.671562E-08 | 7.8862551E-10 |
| 18 | 0 | -2.4278465E-04 | 3.1971382E-06 | -8.0122532E-07 | 1.155067E-08 | -2.3458253E-09 | -2.9371788E-10 | 1.2446729E-10 |
| 19 | 0 | 1.025832E-04 | -3.6999141E-06 | 1.2083498E-06 | -4.4919955E-07 | -4.3895741E-09 | 1.1900643E-08 | -1.1030483E-09 |
| 22 | 0 | 2.4470381E-05 | 7.8740583E-05 | 1.9959312E-05 | -5.2335598E-06 | -7.0848226E-07 | 2.3497712E-07 | -1.3912186E-08 |
| 23 | 0 | -4.377499E-04 | 1.9419403E-04 | -2.8219284E-05 | 4.2244037E-06 | 5.5513183E-07 | -4.0987831E-07 | 4.621676E-08 |
| 24 | 0 | 1.7303708E-04 | -5.7340774E-05 | 1.5163269E-05 | -1.3266879E-06 | -3.0736725E-08 | 1.4120648E-08 | -8.9346079E-10 |
| 25 | 0 | 3.73567E-04 | -3.8471581E-05 | 4.6382788E-06 | -5.0180252E-07 | 2.2549505E-07 | -4.5189851E-08 | 2.4401311E-09 |

| surface | A11 | A12 |
|---|---|---|
| 6 | 1.5230898E-11 | -7.1113191E-13 |
| 7 | 1.6915061E-09 | -1.1232172E-10 |
| 13 | 4.7191081E-10 | -2.0512169E-11 |
| 14 | -1.2511819E-09 | 1.319213E-10 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 22 | 0 | 0 |
| 23 | 0 | 0 |
| 24 | 0 | 0 |
| 25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
