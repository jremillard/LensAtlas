# Zoom lens, 14 elements, 11.45 to 33.529 mm, f/1.87 to 2.91

- lens: US10009524B2/example-3
- source: US10009524B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.45 to 33.529
- f_number: 1.87 to 2.91
- half_field_deg: 40.83 to 16.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device, and camera". It has 14 elements and 8 aspheric surfaces. The focal length is
11.45 to 33.529 mm at f/1.87 to 2.91, with a half field of 40.83 to 16.69 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d15 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.45 | 1.87208 | 40.8312 | 0.5 | 13.8774 | 9.4502 | 2 | 14.5524 | 1.308912 |
| 2 | 19.5998 | 2.33515 | 26.8044 | 6.7751 | 7.8119 | 4.9582 | 13.7003 | 13.9033 | 1.309167 |
| 3 | 33.5295 | 2.91235 | 16.6943 | 13.1973 | 4.1906 | 0.8817 | 28.156 | 12.1663 | 1.299082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.7647 | 4.3182 | 1.48016 / 59.6 | element 1 |
| 2 | -282.856 | d2 | air |  |
| 3 | -98.3227 | 1.15 | 1.85 / 47 | element 2, asphere |
| 4 | 15.1018 | d4 | air | asphere |
| 5 | -87.7008 | 0.9 | 1.90723 / 20.9 | element 3 |
| 6 | 39.504 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 39.504 | 1.2407 | 1.85 / 47 | element 5 |
| 8 | -65.93 | 1.2489 | air |  |
| 9 | -25.4435 | 0.5 | 1.877 / 26.8 | element 6, asphere |
| 10 | -44.052 | 1.3665 | air | asphere |
| 11 | infinity | 1.0434 | air | stop |
| 12 | -15.4805 | 0.6 | 1.43 / 95 | element 7, asphere |
| 13 | 43.5266 | 0.01 | 1.59732 / 42.8 | element 8 |
| 14 | 43.5266 | 2.3399 | 1.98879 / 20.6 | element 9 |
| 15 | -28.1664 | d15 | air |  |
| 16 | 18.2053 | 3.872 | 1.497 / 81.6 | element 10 |
| 17 | -32.0784 | 0.15 | air |  |
| 18 | 50.1021 | 3.0348 | 1.85 / 47 | element 11, asphere |
| 19 | -18.7938 | 0.01 | 1.56732 / 42.8 | element 12 |
| 20 | -18.7938 | 0.7 | 1.6508 / 22.9 | element 13 |
| 21 | 14.2753 | d21 | air |  |
| 22 | 19.4859 | 5.9156 | 1.51845 / 70 | element 14, asphere |
| 23 | 273.979 | d23 | air | asphere |
| 24 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.66603E-05 | -1.65542E-07 | 1.1005E-09 | -4.98313E-12 | 8.99032E-15 |
| 4 | 0 | -1.36753E-05 | -3.04909E-07 | 2.27029E-09 | -1.78104E-11 | 0 |
| 9 | 0 | -1.2891E-04 | -7.98357E-07 | 2.61864E-08 | -7.66611E-10 | 0 |
| 10 | 0 | 1.67441E-05 | 9.35569E-07 | 1.00703E-08 | -4.30087E-10 | 0 |
| 12 | 0 | 1.6578E-04 | 1.37167E-06 | 1.70598E-09 | -1.58908E-10 | 0 |
| 18 | 0 | -5.25692E-05 | -2.58344E-08 | -1.60196E-09 | 7.45356E-12 | 0 |
| 22 | 0 | 1.37651E-06 | -6.68856E-08 | 6.666E-10 | -6.25777E-13 | 0 |
| 23 | 0 | 2.65331E-05 | -2.03694E-07 | 1.99956E-09 | -4.46837E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.45 | mm | 0.0458 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.30856 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8312 deg, position 1 | 8.7 | mm | 0.174 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 19.5998 | mm | 0.0784 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.30851 | mm | 0.0098 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 33.5295 | mm | 0.134 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.29781 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
