# Camera lens, 13 elements, 30.911 mm, f/3.61

- lens: US11906715B2/example-4
- source: US11906715B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.911
- f_number: 3.61
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 30.911 mm at f/3.61, with a half field of
41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.72389 | 2 | 1.81 / 41 | element 1, asphere |
| 2 | 16.34104 | 8.02 | air | asphere |
| 3 | -71.73549 | 1.05 | 1.497 / 81.59 | element 2 |
| 4 | 50.83843 | 5.45 | air |  |
| 5 | -330.93917 | 2.717 | 1.72397 / 28.8 | element 3 |
| 6 | -80.02855 | 4.69 | air |  |
| 7 | 44.14348 | 5.273 | 1.7859 / 44.21 | element 4 |
| 8 | -113.03519 | 6.204 | air |  |
| 9 | 28.92056 | 1.5 | 1.7945 / 45.39 | element 5 |
| 10 | 13.93312 | 6.726 | 1.60311 / 60.64 | element 6 |
| 11 | 368.25947 | 6.547 | air |  |
| 12 | infinity | 5 | air | stop |
| 13 | 40.93425 | 1.5 | 1.9007 / 37.05 | element 7 |
| 14 | 11.21704 | 6.01 | 1.496 / 81.76 | element 8 |
| 15 | -83.89388 | 4.666 | air |  |
| 16 | -46.50945 | 5 | 1.59554 / 61.33 | element 9 |
| 17 | -17.52221 | 1.5 | air |  |
| 18 | 157.26048 | 5.351 | 2.00272 / 19.32 | element 10 |
| 19 | -51.23987 | 1.01 | 1.738 / 32.33 | element 11 |
| 20 | 32.64581 | 3.888 | air |  |
| 21 | -65.49325 | 0.9 | 1.94595 / 17.98 | element 12 |
| 22 | -467.51328 | 3.032 | air |  |
| 23 | infinity | 3.832 | 1.63 / 60 | element 13 |
| 24 | -50.4499 | 27.349 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4155625E-06 | -6.5512662E-07 | 2.6880842E-08 | 3.4247514E-10 | 2.3685629E-11 | -5.8156453E-13 | -6.5088755E-14 |
| 2 | 0 | -1.9107463E-05 | -1.1416274E-06 | -1.1657866E-09 | -4.9500638E-10 | -2.4119314E-10 | 8.3170627E-12 | -7.1324595E-14 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | -7.8198378E-15 | 7.8587704E-17 | -2.3430565E-17 | 2.336634E-18 | 7.622672E-20 | 9.4130546E-21 | -6.2440394E-22 |
| 2 | -7.0073316E-14 | 8.2513891E-15 | -8.6549574E-16 | 2.8635869E-17 | 3.9009264E-18 | -9.5613959E-19 | 7.1920293E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | -4.8935171E-23 | 2.2440208E-24 | 3.5231466E-28 |
| 2 | -3.9924657E-22 | -1.4860612E-22 | 3.4475197E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.911 | mm | 0.124 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
