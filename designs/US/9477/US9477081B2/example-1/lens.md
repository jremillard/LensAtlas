# Wide-angle lens, 13 elements, 2.41 mm, f/1.86

- lens: US9477081B2/example-1
- source: US9477081B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 1.86
- half_field_deg: 58.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 2.41 mm at f/1.86, with a half field of
58.3 degrees.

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
- Half field: 58.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.241 | 1.58313 / 59.46 | element 1, asphere |
| 2 | 13.3282 | 2.631 | air | asphere |
| 3 | 12.85096 | 0.802 | 1.618 / 63.33 | element 2 |
| 4 | 6.08438 | 3.45 | air |  |
| 5 | -22.45186 | 0.802 | 1.43875 / 94.93 | element 3 |
| 6 | 6.08302 | 1.194 | air |  |
| 7 | 55.36161 | 1.137 | 1.90366 / 31.32 | element 4 |
| 8 | 5.437 | 4.102 | 1.738 / 32.26 | element 5 |
| 9 | -10.33862 | 0.288 | air |  |
| 10 | -6.36068 | 1.269 | 1.43875 / 94.93 | element 6 |
| 11 | -660.73765 | 1.487 | air |  |
| 12 | 24.8441 | 3.162 | 1.90366 / 31.32 | element 7 |
| 13 | 5.151 | 3.581 | 1.64769 / 33.79 | element 8 |
| 14 | -14.96221 | 0 | air |  |
| 15 | infinity | 0.181 | air | stop |
| 16 | 9.40417 | 4.941 | 1.43875 / 94.93 | element 9 |
| 17 | -9.40417 | 0.171 | air |  |
| 18 | 28.87657 | 0.811 | 1.883 / 40.76 | element 10 |
| 19 | 5.675 | 4.017 | 1.497 / 81.54 | element 11 |
| 20 | -16.3035 | 0.18 | air |  |
| 21 | 8.75786 | 3.699 | 1.497 / 81.54 | element 12 |
| 22 | -10.062 | 0.801 | 1.90366 / 31.32 | element 13 |
| 23 | -20.67784 | 0.58 | air |  |
| 24 | infinity | 0.09 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.55 | air |  |
| 26 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 29 | infinity | 2.756 | air | to the image |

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
| f | focal length |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
