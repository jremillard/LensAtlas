# Camera lens, 8 elements, 23.689 mm, f/2.06

- lens: US11262563B2/example-1
- source: US11262563B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.689
- f_number: 2.06
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 23.689 mm at f/2.06, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.98019 | 0.59 | 1.71736 / 29.51 | element 1 |
| 2 | 12.429 | 2.67 | 1.883 / 39.22 | element 2 |
| 3 | 64.17602 | 1.57 | air |  |
| 4 | infinity | 5.88 | air | stop |
| 5 | -10.58606 | 0.61 | 1.69895 / 30.05 | element 3 |
| 6 | 42.295 | 4.35 | 1.7725 / 49.61 | element 4 |
| 7 | -15.33039 | 0.2 | air |  |
| 8 | 34.72225 | 5 | 1.8078 / 40.86 | element 5, asphere |
| 9 | -33.47682 | 1.1 | air | asphere |
| 10 | 666.57127 | 2.84 | 1.51633 / 64.06 | element 6, asphere |
| 11 | 135.03773 | 5.86 | air | asphere |
| 12 | -15.17144 | 0.74 | 1.69895 / 30.05 | element 7 |
| 13 | infinity | 0.1 | air |  |
| 14 | 82.50113 | 1.98 | 1.883 / 39.22 | element 8 |
| 15 | infinity | 3.504 | air |  |
| 16 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -1.5217964E-04 | 2.4706739E-04 | -1.9986864E-04 | 1.0534079E-04 | -3.4430391E-05 | 6.9668708E-06 | -8.2587997E-07 |
| 9 | 0 | 4.6707088E-04 | -1.0166693E-04 | 3.6407193E-05 | -1.3756074E-05 | 5.1076177E-06 | -1.2536522E-06 | 1.9023164E-07 |
| 10 | 0 | 6.9988571E-04 | -7.8490068E-05 | -2.3476671E-05 | 1.7123418E-05 | -4.1267936E-06 | 5.0213388E-07 | -1.9486235E-09 |
| 11 | 0 | -2.3771611E-04 | 1.7211189E-04 | -4.3702546E-06 | -1.5476285E-05 | 5.28845E-06 | -6.7258964E-07 | 1.391751E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 4.6910827E-08 | -5.798158E-10 | 2.2371123E-10 | -6.8464232E-11 | 7.0551541E-12 | -3.2955028E-13 | 6.0646736E-15 |
| 9 | -1.558771E-08 | 2.8140078E-10 | 3.263645E-11 | 5.0343516E-12 | -1.2681241E-12 | 8.7906193E-14 | -2.0482602E-15 |
| 10 | -8.2542881E-09 | 1.015163E-09 | -3.1786078E-11 | -2.6828331E-12 | 1.9590923E-13 | 6.6935119E-15 | -8.573523E-16 |
| 11 | 1.0109269E-08 | -1.2035642E-09 | 5.9393956E-11 | -3.9309708E-12 | 6.5830604E-13 | -5.2709876E-14 | 1.1668344E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | -3.1163867E-18 | -7.1851751E-19 | 1.1695193E-20 | 1.864465E-21 |
| 9 | -4.9884016E-19 | 5.273262E-19 | -1.8316881E-19 | 8.413898E-21 |
| 10 | -4.4918245E-18 | 1.6151998E-18 | 8.0183252E-20 | -8.8086271E-21 |
| 11 | 2.1822742E-17 | 3.534685E-19 | 3.5695647E-19 | -3.5705496E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.689 | mm | 0.0948 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from surface 15, plane plates counted as thickness / index |  | 4.861 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.0 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
- The printed Bf is measured in air from the flat rear face of the last lens (surface 15).
