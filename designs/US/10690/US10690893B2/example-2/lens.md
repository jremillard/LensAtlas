# Camera lens, 11 elements, 24.522 mm, f/2.78

- lens: US10690893B2/example-2
- source: US10690893B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.522
- f_number: 2.78
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 24.522 mm at f/2.78, with a half field of
20.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -920.32691 | 1.8 | 1.48749 / 70.24 | element 1 |
| 2 | 14.56224 | 6.553 | air |  |
| 3 | 42.62653 | 3.448 | 1.69714 / 56.64 | element 2 |
| 4 | -35.96338 | 3.152 | air |  |
| 5 | -28.40561 | 1.3 | 1.59973 / 38.03 | element 3 |
| 6 | 22.70481 | 1 | air |  |
| 7 | 27.48814 | 4.605 | 1.79999 / 48 | element 4 |
| 8 | -14.60566 | 1.312 | 1.55829 / 44.07 | element 5 |
| 9 | 65.92328 | 8.012 | air |  |
| 10 | infinity | 2.5 | air | stop |
| 11 | 30.65292 | 2.506 | 1.79999 / 27.23 | element 6 |
| 12 | -111.24384 | 2.638 | air |  |
| 13 | 18.16352 | 2.833 | 1.56321 / 43.15 | element 7 |
| 14 | 11.37307 | 3.5 | air |  |
| 15 | infinity | 4.636 | 1.497 / 81.61 | element 8 |
| 16 | -9.49637 | 1 | 1.86826 / 21.59 | element 9 |
| 17 | -835.50956 | 5.904 | air |  |
| 18 | -21.08084 | 3.342 | 1.89401 / 38.6 | element 10 |
| 19 | -15.20987 | 0.3 | air |  |
| 20 | 64.62855 | 4.658 | 1.80348 / 40.45 | element 11, asphere |
| 21 | -45.02296 | 5 | air | asphere |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 14.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | 3.3306691E-20 | -1.3787514E-06 | -6.0741244E-06 | 7.2702382E-07 | 7.2942088E-08 | -1.9065327E-08 | 7.887655E-12 |
| 21 | 0 | 1.6653345E-20 | -8.4134939E-07 | -4.3751197E-06 | 2.8685558E-07 | 9.3256132E-08 | -1.2754837E-08 | -6.957484E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 20 | 1.980351E-10 | -6.0417744E-12 | -9.5317863E-13 | 4.2609183E-14 | 1.8325306E-15 | -9.2863835E-17 |
| 21 | 1.6376365E-10 | 4.0355928E-13 | -9.0654578E-13 | 1.695169E-14 | 1.9460777E-15 | -5.5618455E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.522 | mm | 0.0981 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.012 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
