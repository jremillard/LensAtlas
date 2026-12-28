# Wide-angle lens, 13 elements, 2.4 mm, f/1.84

- lens: US9477081B2/example-2
- source: US9477081B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 1.84
- half_field_deg: 58.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 2.4 mm at f/1.84, with a half field of
58.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.241 | 1.58313 / 59.46 | element 1, asphere |
| 2 | 13.3282 | 3.132 | air | asphere |
| 3 | 16.96276 | 0.802 | 1.497 / 81.54 | element 2 |
| 4 | 5.67439 | 3.314 | air |  |
| 5 | -19.22037 | 0.802 | 1.497 / 81.54 | element 3 |
| 6 | 5.946 | 1.224 | air |  |
| 7 | 100.51133 | 2.576 | 1.92286 / 18.9 | element 4 |
| 8 | 9.504 | 3.4 | 1.80518 / 25.42 | element 5 |
| 9 | -9.504 | 0.204 | air |  |
| 10 | -7.00031 | 2.65 | 1.883 / 40.76 | element 6 |
| 11 | -11.32777 | 1.17 | air |  |
| 12 | 17.3716 | 1.837 | 1.804 / 46.58 | element 7 |
| 13 | 4.348 | 3.27 | 1.60562 / 43.7 | element 8 |
| 14 | -165.01808 | 1.002 | air |  |
| 15 | infinity | 1.511 | air | stop |
| 16 | 10.33944 | 2.882 | 1.497 / 81.54 | element 9 |
| 17 | -10.33944 | 0.171 | air |  |
| 18 | 23.39187 | 0.811 | 1.883 / 40.76 | element 10 |
| 19 | 5.491 | 3.354 | 1.43875 / 94.93 | element 11 |
| 20 | -12.4928 | 0.171 | air |  |
| 21 | 8.10572 | 3.732 | 1.43875 / 94.93 | element 12 |
| 22 | -8.10572 | 0.795 | 1.883 / 40.76 | element 13 |
| 23 | -16.19352 | 1 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.936 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45.196974 | 4.7400288E-03 | -1.4081537E-03 | 1.7195504E-04 | -8.576199E-06 | -4.4695152E-08 | 1.3075246E-08 | 3.3224865E-10 |
| 2 | -0.38061934 | 5.7738024E-03 | -1.6826135E-03 | 1.7438106E-04 | -6.6888333E-06 | 3.6873974E-08 | -1.0298212E-09 | 5.1736837E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2827768E-11 | -1.1292686E-11 | 3.3804326E-13 | 6.0928103E-15 | 3.046274E-18 | 8.2222957E-19 | 1.2548862E-19 |
| 2 | 2.0977521E-11 | -1.3452757E-11 | 4.7614258E-13 | 2.4109259E-14 | -9.0689692E-19 | -3.3286134E-19 | -7.0378569E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 1.152257E-20 | -1.4907651E-22 | -3.7432254E-22 |
| 2 | -1.4790654E-20 | -2.7969952E-21 | -4.7731322E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
