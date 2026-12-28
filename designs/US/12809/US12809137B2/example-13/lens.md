# Zoom lens, 10 elements, 12.86 to 24.44 mm, f/5.16 to 6.87

- lens: US12809137B2/example-13
- source: US12809137B2
- example: Example 13, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.86 to 24.44
- f_number: 5.16 to 6.87
- half_field_deg: 53 to 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 8 aspheric surfaces. The focal length is 12.86 to 24.44
mm at f/5.16 to 6.87, with a half field of 53 to 30.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.86 | 5.16 | 53 | 17.6 | 1.19 | 10.53 | 13.92 |
| 2 | 18.19 | 5.95 | 39 | 7.54 | 2.22 | 12.81 | 15.61 |
| 3 | 24.44 | 6.87 | 30.1 | 1.19 | 3.76 | 5.62 | 26.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.4976 | 0.947 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5 | 5.2567 | air |  |
| 3 | 57.842 | 1.2831 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 10.2605 | 6.2241 | air | asphere |
| 5 | 43.0964 | 3.0937 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 129.4942 | d6 | air | asphere |
| 7 | -29.9826 | 2.0002 | 1.497 / 81.54 | element 4, asphere |
| 8 | -13.1221 | 6.236 | air | asphere |
| 9 | infinity | 2.7836 | air | stop |
| 10 | 10.9139 | 3.76 | 1.43875 / 94.66 | element 5 |
| 11 | -8.7511 | 0.4732 | 1.883 / 39.22 | element 6 |
| 12 | 29.0559 | 2.7601 | 1.60342 / 38.03 | element 7 |
| 13 | -9.8636 | 2.6764 | air |  |
| 14 | 33.8392 | 0.7501 | 1.53409 / 55.87 | element 8, asphere |
| 15 | 125.7765 | d15 | air | asphere |
| 16 | 53.1115 | 0.49 | 1.77535 / 50.31 | element 9 |
| 17 | 15.3592 | d17 | air |  |
| 18 | -18.412 | 0.9998 | 1.48749 / 70.24 | element 10 |
| 19 | -21.3727 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1974923E-04 | -1.1184244E-06 | 3.4939609E-09 | 0 |
| 4 | 0 | 1.0065031E-04 | -5.4455344E-07 | -2.1617484E-08 | 3.0446393E-11 |
| 5 | 0 | -6.7253122E-05 | -1.3729278E-06 | 1.0758193E-09 | -5.7244838E-12 |
| 6 | 0 | -1.0648038E-04 | -1.4050329E-06 | 1.1420789E-08 | -5.2707175E-11 |
| 7 | 0 | -2.7876711E-04 | 3.8709538E-08 | -6.4462637E-08 | -1.5535226E-09 |
| 8 | 0 | -1.8924951E-04 | -3.9396139E-08 | -2.6355724E-08 | -1.7688698E-09 |
| 14 | 0 | -2.3857464E-05 | 4.9126277E-08 | 3.7660767E-08 | -1.0355652E-09 |
| 15 | 0 | 1.3158512E-04 | 1.153465E-06 | 2.5538765E-08 | -5.7863146E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.86 | mm | 0.0514 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.92 | mm | 0.0557 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 18.19 | mm | 0.0728 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.61 | mm | 0.0624 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 24.44 | mm | 0.0978 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.92 | mm | 0.108 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
